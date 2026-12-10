# Reverse Coding Challenge: Backend

An expected-output generator for 14 predefined problems. It is not a judge and
never executes participant code. No database, no authentication.

## Architecture

Request → `api/` → `services/execution` → `services/registry` →
`problems/problem_NN.run(text)` → `validators/` → result.

    app/main.py        app setup, health, error handlers, CORS
    app/api/           routes
    app/problems/      one module per problem, plus metadata.py (statements)
    app/services/      registry and execution
    app/validators/    shared parsing and validation
    app/schemas/       request and response models
    tests/             pytest suite
    loadtest.py        load test

## Setup and run (Python 3.11+)

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Swagger UI: http://127.0.0.1:8000/docs

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/health` | `{"status": "healthy"}` |
| GET | `/api/problems` | all problems |
| GET | `/api/problems/{id}` | one problem |
| POST | `/api/problems/{id}/run` | expected output |

    curl -X POST http://127.0.0.1:8000/api/problems/13/run \
      -H "Content-Type: application/json" \
      -d '{"input": "5\n10 20 30 40 50"}'

Success (200):

    {"problem_id": 13, "status": "success", "output": "150",
     "execution_time_ms": 0.05}

Error (422 invalid input, 404 unknown ID, 500 internal):

    {"problem_id": 13, "status": "error",
     "error": "Expected 5 array element(s)"}

## Rules to check against your HackerRank statements

- Middle element: lower middle for even N.
- Reverse and Add: -120 gives -120 + -21 = -141.
- No non-repeating character: `-1` (same text as a real answer of "-1").
- Strings: spaces count; space-only strings are rejected.
- String compression is ambiguous if the input contains digits.
- Limits are in `app/problems/metadata.py` and enforced in the modules.

## Adding a problem

1. Create `app/problems/problem_15.py` with `run(text: str) -> str`.
2. Append its entry to `METADATA` in `metadata.py`.
3. Add the module to the import and `_MODULES` in `services/registry.py`.
4. Add tests, and update the ID range in the existing tests.

Routes do not change.

## Tests

    pytest

## Concurrency

`async` helps while a request waits on I/O; it does not run Python
computations in parallel. The run route is a plain `def`, so it executes in a
thread pool and keeps the event loop free, but the GIL still lets only one
thread per process run Python at a time. Extra Uvicorn workers (processes)
give parallelism when there are CPU cores for them.

There is no hard execution timeout, since Python threads cannot be killed
safely. Run time is bounded by the input limits. Clients should set their own
request timeout (about 10 s). There is no rate limit.

## Load testing

    uvicorn app.main:app --workers 2 --no-access-log
    python loadtest.py http://127.0.0.1:8000      # no pause between requests
    python loadtest.py http://127.0.0.1:8000 1    # 1 s pause

Measured locally: 1 CPU core, Python 3.12, 2 workers, sample-sized inputs,
load generator on the same machine. 20 requests per user.

| Users | Pause | Avg ms | Median ms | p95 ms | Req/s | Errors |
|--:|--:|--:|--:|--:|--:|--:|
| 10 | 0 | 20.6 | 18.2 | 42.5 | 431 | 0% |
| 40 | 0 | 97.5 | 66.7 | 281.5 | 364 | 0% |
| 80 | 0 | 208.3 | 141.6 | 652.9 | 331 | 0% |
| 100 | 0 | 262.9 | 171.3 | 832.1 | 330 | 0% |
| 10 | 1 s | 6.7 | 5.6 | 15.5 | 10 | 0% |
| 40 | 1 s | 9.3 | 5.0 | 41.2 | 39 | 0% |
| 80 | 1 s | 14.8 | 5.9 | 71.6 | 78 | 0% |
| 100 | 1 s | 15.2 | 5.6 | 61.6 | 98 | 0% |

Bottleneck: CPU. Throughput levels off and latency grows with queued requests.
These results do not prove Render performance or behaviour with many
maximum-size inputs. Run the script against the deployed URL before the event.

## Render deployment

1. Push this folder to a Git repository.
2. In Render, choose New → Blueprint and select the repository (`render.yaml`).
3. Set `ALLOWED_ORIGINS` to your frontend URL (comma-separated if several).
4. Check `https://<service>.onrender.com/api/health`.

Use a paid instance for the event: free services sleep when idle. Start with
2 workers and load test the deployed service. Avoid deploying mid-contest.
