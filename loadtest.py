
"""Load test: python loadtest.py [base_url] [think_seconds]"""

import asyncio
import random
import statistics
import sys
from time import perf_counter

import httpx


BASE = (
    sys.argv[1].rstrip("/")
    if len(sys.argv) > 1
    else "https://reverse-coding-dmku.onrender.com"
)

THINK = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0

REQUESTS_PER_USER = 20
USER_STAGES = (10, 40, 80, 100)

# Timeout configuration
TIMEOUT = httpx.Timeout(
    connect=20.0,
    read=60.0,
    write=20.0,
    pool=20.0,
)


def percentile(values, percent):
    """Calculate percentile using nearest-rank method."""
    if not values:
        return 0.0

    sorted_values = sorted(values)
    index = max(
        0,
        int(len(sorted_values) * percent + 0.999999) - 1
    )

    return sorted_values[min(index, len(sorted_values) - 1)]


async def get_problems(client):
    """Fetch problems, retrying if the API times out."""

    for attempt in range(3):
        try:
            response = await client.get("/api/problems")
            response.raise_for_status()

            problems = response.json()

            if not isinstance(problems, list) or not problems:
                raise ValueError("Invalid or empty problem list")

            for problem in problems:
                if not problem.get("samples"):
                    raise ValueError(
                        f"Problem {problem.get('id')} has no samples"
                    )

            return problems

        except httpx.TimeoutException:
            print(
                f"Problem-list request timed out. "
                f"Retry {attempt + 1}/3"
            )

            if attempt == 2:
                raise

            await asyncio.sleep(5)

        except httpx.HTTPStatusError as exc:
            print(
                f"API returned HTTP {exc.response.status_code}"
            )
            raise

    raise RuntimeError("Unable to fetch problems")


async def user(client, problems, times, errors):
    """Simulate one participant."""

    for _ in range(REQUESTS_PER_USER):

        problem = random.choice(problems)
        sample = random.choice(problem["samples"])

        start = perf_counter()

        try:
            response = await client.post(
                f"/api/problems/{problem['id']}/run",
                json={"input": sample["input"]},
            )

            if response.status_code != 200:
                errors.append(
                    f"HTTP {response.status_code}: "
                    f"Problem {problem['id']}"
                )

        except httpx.TimeoutException:
            errors.append(
                f"Timeout: Problem {problem['id']}"
            )

        except httpx.HTTPError as exc:
            errors.append(
                f"{type(exc).__name__}: Problem {problem['id']}"
            )

        except Exception as exc:
            errors.append(
                f"{type(exc).__name__}: {exc}"
            )

        elapsed = (perf_counter() - start) * 1000
        times.append(elapsed)

        if THINK > 0:
            await asyncio.sleep(THINK)


async def stage(users):
    """Run one concurrency stage."""

    times = []
    errors = []

    limits = httpx.Limits(
        max_connections=users,
        max_keepalive_connections=users,
    )

    async with httpx.AsyncClient(
        base_url=BASE,
        timeout=TIMEOUT,
        limits=limits,
        follow_redirects=True,
    ) as client:

        # Fetch problems before starting the load test.
        problems = await get_problems(client)

        print(f"Questions discovered: {len(problems)}")

        expected = users * REQUESTS_PER_USER

        print(f"Expected requests: {expected}")

        start = perf_counter()

        await asyncio.gather(
            *(
                user(client, problems, times, errors)
                for _ in range(users)
            )
        )

        elapsed = perf_counter() - start

    total = len(times)
    successful = total - len(errors)

    if not total:
        print("No requests completed.")
        return

    print("\nRESULTS")
    print("-" * 55)

    print(f"Concurrent users: {users}")
    print(f"Total requests:   {total}")
    print(f"Successful:       {successful}")
    print(f"Failed:           {len(errors)}")
    print(f"Duration:         {elapsed:.2f} seconds")

    print(
        f"Throughput:       {total / elapsed:.2f} requests/sec"
    )

    print(
        f"Success rate:     {successful / total * 100:.2f}%"
    )

    print(
        f"Average latency:  {statistics.mean(times):.2f} ms"
    )

    print(
        f"Median latency:   {statistics.median(times):.2f} ms"
    )

    print(
        f"P95 latency:      {percentile(times, 0.95):.2f} ms"
    )

    print(
        f"P99 latency:      {percentile(times, 0.99):.2f} ms"
    )

    print(
        f"Maximum latency:  {max(times):.2f} ms"
    )

    if errors:
        print("\nFIRST 10 ERRORS:")

        for error in errors[:10]:
            print("-", error)

    print("-" * 55)


async def main():

    print("=" * 65)
    print("REVERSE CODING LOAD TEST")
    print("=" * 65)

    print(f"Target: {BASE}")
    print(f"Requests per user: {REQUESTS_PER_USER}")
    print(f"Think time: {THINK}s")
    print(f"Concurrency stages: {USER_STAGES}")

    print("=" * 65)

    for users in USER_STAGES:

        print(
            f"\nTesting with {users} concurrent users..."
        )

        try:
            await stage(users)

        except httpx.HTTPError as exc:
            print(f"Stage failed: {type(exc).__name__}: {exc}")
            print("Check your Render service and API logs.")
            break

        except Exception as exc:
            print(f"Unexpected error: {type(exc).__name__}: {exc}")
            break

    print("\nLOAD TEST FINISHED")


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nLoad test interrupted.")
