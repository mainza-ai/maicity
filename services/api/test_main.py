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


def test_resolve_zip_exact_and_leading_zero():
    r = client.post("/api/v1/location/resolve", json={"zip": "10001"})
    assert r.status_code == 200
    b = r.json()
    assert (b["city"], b["state"], b["precision"]) == ("New York", "NY", "zip5")
    r2 = client.get("/api/v1/location/resolve", params={"zip": "00501"})
    assert r2.json()["city"] == "Holtsville"  # leading zero preserved


def test_resolve_zip_plus4_and_prefix_fallback():
    b = client.post("/api/v1/location/resolve", json={"zip": "90210-1234"}).json()
    assert b["zip5"] == "90210" and b["plus4"] == "1234"
    assert b["state"] == "CA" and b["precision"] == "zip3-region" and b["city"] is None


def test_resolve_zip_invalid():
    for bad in ["ABC", "1234", "100011", ""]:
        assert client.post("/api/v1/location/resolve", json={"zip": bad}).status_code == 400


def test_feeds_registry_complete():
    b = client.get("/api/v1/feeds").json()
    ids = {f["id"] for f in b["feeds"]}
    assert {"census-acs", "nws", "fema", "gtfs", "osm", "parcels"} <= ids
    for f in b["feeds"]:
        assert f["ttl"] and f["license"] and f["status"]


def test_location_context_enrichment():
    b = client.get("/api/v1/location/context", params={"zip": "10001"}).json()
    assert b["context"]["precision"] == "zip5"
    assert len(b["feeds"]) >= 5
    assert b["relevance"] and any("New York" in r or "instance" in r for r in b["relevance"])


def test_http_non_loopback_rejected():
    client.post("/api/v1/llm/settings", json={
        "mode": "hosted", "endpoint": "http://example.com/v1", "model": "m"})
    r = client.post("/api/v1/llm/test", json={"key": "x"})
    assert r.status_code == 400
