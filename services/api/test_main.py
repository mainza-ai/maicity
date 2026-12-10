from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_settings_roundtrip_never_returns_key():
    r = client.post("/api/v1/llm/settings", json={
        "mode": "local",
        "endpoint": "http://localhost:11434/v1",
        "model": "test-model",
        "capabilities": {"memory": True},
    })
    assert r.status_code == 200
    body = r.json()
    assert body["mode"] == "local" and body["model"] == "test-model"
    assert body["capabilities"]["memory"] is True
    assert "key" not in body


def test_test_connection_none_mode():
    client.post("/api/v1/llm/settings", json={"mode": "none", "endpoint": "", "model": ""})
    r = client.post("/api/v1/llm/test", json={})
    assert r.status_code == 200
    assert r.json()["ok"] is False


def test_http_non_loopback_rejected():
    client.post("/api/v1/llm/settings", json={
        "mode": "hosted", "endpoint": "http://example.com/v1", "model": "m"})
    r = client.post("/api/v1/llm/test", json={"key": "x"})
    assert r.status_code == 400
