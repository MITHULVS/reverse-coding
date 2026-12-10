"""Load test: python loadtest.py [base_url] [think_seconds]."""
import asyncio
import random
import statistics
import sys
from time import perf_counter

import httpx

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
THINK = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
REQUESTS_PER_USER = 20


async def user(client, problems, times, errors):
    for _ in range(REQUESTS_PER_USER):
        problem = random.choice(problems)
        start = perf_counter()
        try:
            response = await client.post(
                f"/api/problems/{problem['id']}/run",
                json={"input": problem["sample_input"]})
            if response.status_code != 200:
                errors.append(response.status_code)
        except httpx.HTTPError as exc:
            errors.append(type(exc).__name__)
        times.append((perf_counter() - start) * 1000)
        await asyncio.sleep(THINK)


async def stage(users):
    times, errors = [], []
    limits = httpx.Limits(max_connections=users)
    async with httpx.AsyncClient(
            base_url=BASE, timeout=10, limits=limits) as client:
        problems = (await client.get("/api/problems")).json()
        start = perf_counter()
        await asyncio.gather(*(user(client, problems, times, errors)
                               for _ in range(users)))
        elapsed = perf_counter() - start
    print(f"users={users:3} requests={len(times)} "
          f"avg={statistics.mean(times):.1f}ms "
          f"median={statistics.median(times):.1f}ms "
          f"p95={statistics.quantiles(times, n=20)[-1]:.1f}ms "
          f"rps={len(times) / elapsed:.0f} "
          f"errors={100 * len(errors) / len(times):.1f}%")


async def main():
    for users in (10, 40, 80, 100):
        await stage(users)


asyncio.run(main())
