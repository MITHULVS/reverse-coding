
"""Load test: python loadtest.py [base_url] [think_seconds]."""

import asyncio
import random
import statistics
import sys
from time import perf_counter

import httpx

BASE = (
    sys.argv[1]
    if len(sys.argv) > 1
    else "http://127.0.0.1:8000"
)

THINK = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0

REQUESTS_PER_USER = 20
USER_STAGES = (10, 40, 80, 100)


def percentile(values, percent):
    """Calculate percentile using nearest-rank method."""
    sorted_values = sorted(values)
    index = max(0, int(len(sorted_values) * percent + 0.999999) - 1)
    return sorted_values[min(index, len(sorted_values) - 1)]


async def user(client, problems, times, errors):
    for _ in range(REQUESTS_PER_USER):
        problem = random.choice(problems)

        # Select one of the two sample inputs.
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

        except httpx.HTTPError as exc:
            errors.append(type(exc).__name__)

        times.append((perf_counter() - start) * 1000)

        if THINK > 0:
            await asyncio.sleep(THINK)


async def stage(users):
    times = []
    errors = []

    limits = httpx.Limits(
        max_connections=users,
        max_keepalive_connections=users,
    )

    timeout = httpx.Timeout(15.0)

    async with httpx.AsyncClient(
        base_url=BASE,
        timeout=timeout,
        limits=limits,
    ) as client:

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

        start = perf_counter()

        await asyncio.gather(
            *(
                user(client, problems, times, errors)
                for _ in range(users)
            )
        )

        elapsed = perf_counter() - start

    total = len(times)

    if not total:
        print(f"users={users}: No requests completed")
        return

    print(
        f"users={users:3} "
        f"requests={total} "
        f"avg={statistics.mean(times):.1f}ms "
        f"median={statistics.median(times):.1f}ms "
        f"p95={percentile(times, 0.95):.1f}ms "
        f"rps={total / elapsed:.1f} "
        f"errors={100 * len(errors) / total:.1f}%"
    )

    if errors:
        print("Error details:", errors[:10])


async def main():
    print(f"Target: {BASE}")
    print(f"Requests per user: {REQUESTS_PER_USER}")
    print(f"Think time: {THINK}s")
    print("-" * 75)

    for users in USER_STAGES:
        print(f"\nTesting with {users} concurrent users...")
        await stage(users)


if __name__ == "__main__":
    asyncio.run(main())
