"""MaiCity core service — Phase 1 scaffold (docs/STACK.md, docs/LLM.md).

Deliberately small and honest about scope:
- GET  /health                  liveness for Compose/healthchecks
- GET  /api/v1/llm/settings     current engine settings (NEVER returns the key)
- POST /api/v1/llm/settings     update mode/endpoint/model/capabilities (in-memory until the Postgres vault lands)
- POST /api/v1/llm/test         server-side connection probe (the browser-side
                                probe in app/ cannot reach localhost from an
                                HTTPS page; the town server can)

The API key is accepted only to test a hosted connection and is never
stored, returned, or logged by this scaffold. Phase 1 replaces the
in-memory settings store with the town Postgres vault (docs/LLM.md §4).
"""
import json
import urllib.error
import urllib.request
from urllib.parse import urlparse

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="MaiCity Core", version="0.1.0")

_settings = {
    "mode": "none",  # none | local | hosted
    "endpoint": "",
    "model": "",
    "capabilities": {"briefings": True, "embeddings": True, "memory": False, "living": False},
    "tested": False,
}


class LlmSettingsIn(BaseModel):
    mode: str = Field(pattern="^(none|local|hosted)$")
    endpoint: str = ""
    model: str = ""
    capabilities: dict = {}


class LlmTestIn(BaseModel):
    key: str = ""  # used for this probe only; never stored or returned


def public_settings() -> dict:
    return {k: v for k, v in _settings.items()}


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "maicity-core", "version": "0.1.0"}


@app.get("/api/v1/llm/settings")
def get_settings() -> dict:
    return public_settings()


@app.post("/api/v1/llm/settings")
def update_settings(body: LlmSettingsIn) -> dict:
    _settings.update(
        mode=body.mode,
        endpoint=body.endpoint.strip().rstrip("/"),
        model=body.model.strip(),
        capabilities={**_settings["capabilities"], **body.capabilities},
        tested=False,
    )
    return public_settings()


def _guard_url(raw: str, mode: str) -> str:
    """SSRF-light guard for the scaffold: https anywhere, http only to loopback."""
    parsed = urlparse(raw)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise HTTPException(status_code=400, detail="endpoint must be an http(s) URL")
    host = parsed.hostname or ""
    loopback = host in {"localhost", "127.0.0.1", "::1"}
    if parsed.scheme == "http" and not loopback:
        raise HTTPException(status_code=400, detail="plain http is only allowed to loopback endpoints")
    if mode == "local" and not loopback:
        raise HTTPException(status_code=400, detail="local mode endpoint must be loopback (the town box)")
    return raw.rstrip("/")


@app.post("/api/v1/llm/test")
def test_connection(body: LlmTestIn) -> dict:
    mode, base, model = _settings["mode"], _settings["endpoint"], _settings["model"]
    if mode == "none":
        return {"ok": False, "detail": "No-AI mode selected — nothing to connect; the core town record needs no engine."}
    if not base or not model:
        raise HTTPException(status_code=400, detail="endpoint and model are required before testing")
    base = _guard_url(base, mode)
    headers = {"Content-Type": "application/json"}
    if body.key:
        headers["Authorization"] = f"Bearer {body.key}"
    elif mode == "hosted":
        raise HTTPException(status_code=400, detail="hosted mode needs a key for the probe (sent once, never stored)")

    if mode == "local":
        req = urllib.request.Request(base + "/models", headers=headers)
    else:
        payload = json.dumps({
            "model": model,
            "messages": [{"role": "user", "content": "ping"}],
            "max_tokens": 1,
        }).encode()
        req = urllib.request.Request(base + "/chat/completions", data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            status = resp.status
    except urllib.error.HTTPError as e:
        return {"ok": False, "detail": f"endpoint answered HTTP {e.code} — usually a wrong model name or key"}
    except Exception as e:  # network/CORS-class failures land here server-side as connection errors
        return {"ok": False, "detail": f"could not reach endpoint ({type(e).__name__}) — is the local server running?"}
    if status == 200:
        _settings["tested"] = True
        return {"ok": True, "detail": f"connected: {model} answered at {base}"}
    return {"ok": False, "detail": f"endpoint answered HTTP {status}"}
