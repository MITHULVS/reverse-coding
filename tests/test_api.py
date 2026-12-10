import asyncio

import httpx
import pytest

from app.main import app
from app.schemas.request import MAX_INPUT_CHARS
from app.services.registry import registry


def call(method: str, url: str, **kwargs) -> httpx.Response:
    async def send():
        transport = httpx.ASGITransport(app=app)
        async with httpx.AsyncClient(
                transport=transport, base_url="http://test") as client:
            return await client.request(method, url, **kwargs)

    return asyncio.run(send())


def test_health():
    assert call("GET", "/api/health").json() == {"status": "healthy"}


def test_list_and_detail():
    problems = call("GET", "/api/problems").json()
    assert [p["id"] for p in problems] == list(range(1, 15))
    for problem in problems:
        assert call("GET", f"/api/problems/{problem['id']}").json() == problem


@pytest.mark.parametrize("info", registry.all(), ids=lambda p: str(p.id))
def test_run(info):
    response = call("POST", f"/api/problems/{info.id}/run",
                    json={"input": info.sample_input})
    body = response.json()
    assert response.status_code == 200
    assert set(body) == {"problem_id", "status", "output",
                         "execution_time_ms"}
    assert body["output"] == info.sample_output


def test_invalid_input():
    response = call("POST", "/api/problems/13/run", json={"input": "5\n1"})
    assert response.status_code == 422
    assert response.json() == {"problem_id": 13, "status": "error",
                               "error": "Expected 5 array element(s)"}


@pytest.mark.parametrize("body", [
    {}, {"input": 5}, {"input": "1", "code": "x"},
    {"input": "1" * (MAX_INPUT_CHARS + 1)},
])
def test_bad_body(body):
    response = call("POST", "/api/problems/12/run", json=body)
    assert response.status_code == 422
    assert response.json()["status"] == "error"


def test_unknown_problem():
    assert call("GET", "/api/problems/99").status_code == 404
    response = call("POST", "/api/problems/99/run", json={"input": "1"})
    assert response.status_code == 404
    assert response.json()["status"] == "error"


def test_internal_error_is_hidden(monkeypatch):
    def boom(*_):
        raise RuntimeError("secret")

    monkeypatch.setattr("app.api.problems.execute", boom)

    async def send():
        transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
        async with httpx.AsyncClient(
                transport=transport, base_url="http://test") as client:
            return await client.post("/api/problems/1/run",
                                     json={"input": "1"})

    response = asyncio.run(send())
    assert response.status_code == 500
    assert "secret" not in response.text
