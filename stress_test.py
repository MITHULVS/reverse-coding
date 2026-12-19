
import asyncio
import random
import statistics
from collections import Counter
from time import perf_counter

import httpx


# ================= CONFIGURATION =================

BASE_URL = "https://reverse-coding-dmku.onrender.com"

CONCURRENT_USERS = 100
TEST_DURATION_SECONDS = 300  # 5 minutes

TIMEOUT = httpx.Timeout(
    connect=20.0,
    read=60.0,
    write=20.0,
    pool=20.0,
)

# ==================================================


latencies = []
status_codes = Counter()
errors = Counter()

total_requests = 0
completed_requests = 0

stats_lock = asyncio.Lock()


def percentile(values, p):
    if not values:
        return 0.0

    values = sorted(values)
    index = int(len(values) * p + 0.999999) - 1

    return values[max(0, min(index, len(values) - 1))]


async def get_problems(client):
    """Fetch all available problems."""

    for attempt in range(3):
        try:
            response = await client.get("/api/problems")
            response.raise_for_status()

            problems = response.json()

            if not isinstance(problems, list) or not problems:
                raise ValueError("Invalid problem list")

            for problem in problems:
                if not problem.get("samples"):
                    raise ValueError(
                        f"Problem {problem.get('id')} has no samples"
                    )

            return problems

        except httpx.TimeoutException:
            print(f"Initial request timeout. Retry {attempt + 1}/3")

            if attempt == 2:
                raise

            await asyncio.sleep(5)

    raise RuntimeError("Could not retrieve problems")


async def send_request(client, problem):
    """Send one problem execution request."""

    global total_requests, completed_requests

    problem_id = problem["id"]
    sample = random.choice(problem["samples"])

    start = perf_counter()

    try:
        response = await client.post(
            f"/api/problems/{problem_id}/run",
            json={"input": sample["input"]},
        )

        elapsed = (perf_counter() - start) * 1000

        async with stats_lock:
            total_requests += 1
            completed_requests += 1
            latencies.append(elapsed)
            status_codes[response.status_code] += 1

            if response.status_code >= 500:
                errors["server_errors"] += 1

            elif response.status_code >= 400:
                errors["client_errors"] += 1

    except httpx.TimeoutException:
        elapsed = (perf_counter() - start) * 1000

        async with stats_lock:
            total_requests += 1
            completed_requests += 1
            latencies.append(elapsed)
            errors["timeouts"] += 1

    except httpx.HTTPError as exc:
        elapsed = (perf_counter() - start) * 1000

        async with stats_lock:
            total_requests += 1
            completed_requests += 1
            latencies.append(elapsed)
            errors["network_errors"] += 1

    except Exception:
        elapsed = (perf_counter() - start) * 1000

        async with stats_lock:
            total_requests += 1
            completed_requests += 1
            latencies.append(elapsed)
            errors["other_errors"] += 1


async def participant(client, problems, deadline):
    """One virtual participant continuously sends requests."""

    while asyncio.get_running_loop().time() < deadline:

        problem = random.choice(problems)

        await send_request(client, problem)


async def progress_monitor(start_time):
    """Print progress every 30 seconds."""

    while True:
        await asyncio.sleep(30)

        elapsed = perf_counter() - start_time

        async with stats_lock:
            count = completed_requests
            failed = sum(errors.values())

        print(
            f"[{elapsed:.0f}s] "
            f"Requests: {count:,} | "
            f"Failures: {failed:,}"
        )

        if elapsed >= TEST_DURATION_SECONDS:
            break


async def main():

    print("=" * 65)
    print("REVERSE CODING - SUSTAINED LOAD TEST")
    print("=" * 65)

    print(f"Target: {BASE_URL}")
    print(f"Concurrent users: {CONCURRENT_USERS}")
    print(f"Duration: {TEST_DURATION_SECONDS} seconds")
    print("Think time: 0 seconds")
    print("=" * 65)

    limits = httpx.Limits(
        max_connections=CONCURRENT_USERS,
        max_keepalive_connections=CONCURRENT_USERS,
    )

    async with httpx.AsyncClient(
        base_url=BASE_URL,
        timeout=TIMEOUT,
        limits=limits,
        follow_redirects=True,
    ) as client:

        # Fetch problems before starting the timed test.
        problems = await get_problems(client)

        print(f"Questions discovered: {len(problems)}")
        print("\nStarting sustained test...\n")

        loop = asyncio.get_running_loop()

        start_time = perf_counter()
        deadline = loop.time() + TEST_DURATION_SECONDS

        monitor = asyncio.create_task(
            progress_monitor(start_time)
        )

        workers = [
            asyncio.create_task(
                participant(client, problems, deadline)
            )
            for _ in range(CONCURRENT_USERS)
        ]

        await asyncio.gather(*workers)

        monitor.cancel()

        try:
            await monitor
        except asyncio.CancelledError:
            pass

        duration = perf_counter() - start_time

    # ================= RESULTS =================

    successful = sum(
        count
        for code, count in status_codes.items()
        if 200 <= code < 300
    )

    failed = total_requests - successful

    print("\n" + "=" * 65)
    print("FINAL LOAD TEST RESULTS")
    print("=" * 65)

    print(f"Concurrent users: {CONCURRENT_USERS}")
    print(f"Test duration: {duration:.2f} seconds")
    print(f"Total requests: {total_requests:,}")
    print(f"Successful: {successful:,}")
    print(f"Failed: {failed:,}")

    if total_requests:
        print(
            f"Success rate: "
            f"{successful / total_requests * 100:.2f}%"
        )

        print(
            f"Throughput: "
            f"{total_requests / duration:.2f} requests/sec"
        )

    if latencies:
        print(
            f"Average latency: "
            f"{statistics.mean(latencies):.2f} ms"
        )

        print(
            f"Median latency: "
            f"{statistics.median(latencies):.2f} ms"
        )

        print(
            f"P95 latency: "
            f"{percentile(latencies, 0.95):.2f} ms"
        )

        print(
            f"P99 latency: "
            f"{percentile(latencies, 0.99):.2f} ms"
        )

        print(
            f"Maximum latency: "
            f"{max(latencies):.2f} ms"
        )

    print("\nHTTP STATUS CODES")

    for code, count in sorted(status_codes.items()):
        print(f"{code}: {count:,}")

    print("\nERROR BREAKDOWN")

    for error, count in errors.items():
        print(f"{error}: {count:,}")

    print("=" * 65)

    print("LOAD TEST COMPLETED")


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nTest interrupted.")

    except Exception as exc:
        print(f"\nTest setup failed: {type(exc).__name__}: {exc}")
