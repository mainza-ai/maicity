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
import re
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


# ---------------------------------------------------------------- location
# Bundled seed dataset (docs/LOCATION.md §5): exact ZIP5 entries are
# approximate label centroids, never precise addresses. Phase 1 replaces
# this table with the versioned quarterly dataset + provider backstops;
# the response contract stays identical.
DATASET_VERSION = "seed-2026.12"
ZIP_SEED = {
    "00501": ("Holtsville", "NY", "Suffolk", 40.815, -73.045, "America/New_York"),
    "00901": ("San Juan", "PR", "San Juan", 18.465, -66.118, "America/Puerto_Rico"),
    "02108": ("Boston", "MA", "Suffolk", 42.357, -71.065, "America/New_York"),
    "02903": ("Providence", "RI", "Providence", 41.824, -71.413, "America/New_York"),
    "04101": ("Portland", "ME", "Cumberland", 43.661, -70.255, "America/New_York"),
    "06510": ("New Haven", "CT", "New Haven", 41.308, -72.928, "America/New_York"),
    "10001": ("New York", "NY", "New York", 40.750, -73.997, "America/New_York"),
    "19103": ("Philadelphia", "PA", "Philadelphia", 39.952, -75.165, "America/New_York"),
    "23510": ("Norfolk", "VA", "City of Norfolk", 36.850, -76.285, "America/New_York"),
    "30301": ("Atlanta", "GA", "Fulton", 33.752, -84.391, "America/New_York"),
    "33101": ("Miami", "FL", "Miami-Dade", 25.775, -80.208, "America/New_York"),
    "37201": ("Nashville", "TN", "Davidson", 36.165, -86.784, "America/Chicago"),
    "38103": ("Memphis", "TN", "Shelby", 35.149, -90.049, "America/Chicago"),
    "43215": ("Columbus", "OH", "Franklin", 39.962, -83.000, "America/New_York"),
    "48226": ("Detroit", "MI", "Wayne", 42.331, -83.046, "America/Detroit"),
    "53203": ("Milwaukee", "WI", "Milwaukee", 43.038, -87.911, "America/Chicago"),
    "55401": ("Minneapolis", "MN", "Hennepin", 44.977, -93.269, "America/Chicago"),
    "60601": ("Chicago", "IL", "Cook", 41.886, -87.618, "America/Chicago"),
    "63101": ("St. Louis", "MO", "St. Louis", 38.627, -90.199, "America/Chicago"),
    "64106": ("Kansas City", "MO", "Jackson", 39.099, -94.578, "America/Chicago"),
    "70112": ("New Orleans", "LA", "Orleans", 29.951, -90.076, "America/Chicago"),
    "75201": ("Dallas", "TX", "Dallas", 32.787, -96.799, "America/Chicago"),
    "78701": ("Austin", "TX", "Travis", 30.271, -97.743, "America/Chicago"),
    "80202": ("Denver", "CO", "Denver", 39.752, -104.999, "America/Denver"),
    "85003": ("Phoenix", "AZ", "Maricopa", 33.448, -112.074, "America/Phoenix"),
    "89101": ("Las Vegas", "NV", "Clark", 36.171, -115.139, "America/Los_Angeles"),
    "90012": ("Los Angeles", "CA", "Los Angeles", 34.061, -118.238, "America/Los_Angeles"),
    "94110": ("San Francisco", "CA", "San Francisco", 37.750, -122.417, "America/Los_Angeles"),
    "96813": ("Honolulu", "HI", "Honolulu", 21.309, -157.858, "Pacific/Honolulu"),
    "97201": ("Portland", "OR", "Multnomah", 45.515, -122.683, "America/Los_Angeles"),
    "98101": ("Seattle", "WA", "King", 47.606, -122.332, "America/Los_Angeles"),
    "99501": ("Anchorage", "AK", "Anchorage", 61.218, -149.900, "America/Anchorage"),
}
# ZIP3 sectional ranges -> state (approximate by construction, USPS structure).
PREFIX_RANGES = [
    ("006", "009", "PR"), ("010", "027", "MA"), ("028", "029", "RI"), ("030", "038", "NH"),
    ("040", "049", "ME"), ("050", "059", "VT"), ("060", "069", "CT"), ("070", "089", "NJ"),
    ("100", "149", "NY"), ("150", "196", "PA"), ("197", "199", "DE"), ("200", "209", "DC"),
    ("210", "219", "MD"), ("220", "246", "VA"), ("247", "269", "WV"), ("270", "289", "NC"),
    ("290", "299", "SC"), ("300", "319", "GA"), ("320", "349", "FL"), ("350", "369", "AL"),
    ("370", "385", "TN"), ("386", "397", "MS"), ("400", "427", "KY"), ("430", "459", "OH"),
    ("460", "479", "IN"), ("480", "499", "MI"), ("500", "528", "IA"), ("529", "549", "WI"),
    ("550", "567", "MN"), ("570", "577", "SD"), ("580", "599", "ND"), ("600", "629", "IL"),
    ("630", "658", "MO"), ("660", "679", "KS"), ("680", "693", "NE"), ("700", "713", "LA"),
    ("714", "729", "AR"), ("730", "749", "OK"), ("750", "799", "TX"), ("800", "816", "CO"),
    ("817", "831", "WY"), ("832", "838", "ID"), ("840", "847", "UT"), ("850", "865", "AZ"),
    ("870", "884", "NM"), ("885", "885", "TX"), ("889", "898", "NV"), ("900", "961", "CA"),
    ("967", "968", "HI"), ("970", "979", "OR"), ("980", "994", "WA"), ("995", "999", "AK"),
]
FIRST_DIGIT_REGION = {
    "0": "Northeast", "1": "Northeast", "2": "Mid-Atlantic / Southeast",
    "3": "Southeast", "4": "Great Lakes", "5": "Midwest", "6": "Central",
    "7": "South Central", "8": "Mountain West", "9": "Pacific West",
}
ZIP_RE = re.compile(r"^(\d{5})(?:-(\d{4}))?$")


class LocationIn(BaseModel):
    zip: str


def resolve_zip(raw: str) -> dict:
    m = ZIP_RE.match((raw or "").strip())
    if not m:
        raise HTTPException(status_code=400, detail="Enter a 5-digit ZIP code (ZIP+4 like 10001-1234 also works).")
    zip5, plus4 = m.group(1), m.group(2)
    region = FIRST_DIGIT_REGION.get(zip5[0], "United States")
    if zip5 in ZIP_SEED:
        city, state, county, lat, lon, tz = ZIP_SEED[zip5]
        return {
            "zip5": zip5, "plus4": plus4, "city": city, "state": state, "county": county,
            "region": region, "lat": lat, "lon": lon, "timezone": tz,
            "precision": "zip5", "source": "bundled-seed", "dataset_version": DATASET_VERSION,
            "instance_candidates": [{"city": city, "state": state, "county": county}],
        }
    prefix = zip5[:3]
    state = next((s for lo, hi, s in PREFIX_RANGES if lo <= prefix <= hi), None)
    candidates = [
        {"city": c, "state": s, "county": co}
        for _, (c, s, co, *_rest) in sorted(ZIP_SEED.items())
        if state and s == state
    ][:3]
    return {
        "zip5": zip5, "plus4": plus4, "city": None, "state": state, "county": None,
        "region": region, "lat": None, "lon": None, "timezone": None,
        "precision": "zip3-region" if state else "zip1-region",
        "source": "bundled-seed", "dataset_version": DATASET_VERSION,
        "instance_candidates": candidates,
    }


@app.post("/api/v1/location/resolve")
def resolve_location(body: LocationIn) -> dict:
    return resolve_zip(body.zip)


@app.get("/api/v1/location/resolve")
def resolve_location_get(zip: str) -> dict:  # noqa: A002 - API contract name
    return resolve_zip(zip)


# ---------------------------------------------------------------- local feeds
# Connector registry (docs/LOCALDATA.md §2). Live fetching lands per-connector
# in Phase 1 behind these exact shapes; statuses are honest about what is
# bundled-seed vs server-fetch vs requires-provider-setup.
FEEDS = [
    {"id": "census-acs", "name": "US Census ACS 5-year (ZCTA demographics)", "kind": "demographics",
     "auth": "free key; bulk-download once, serve offline", "ttl": "annual release (cache 365d)",
     "license": "US government public data", "status": "seed-bundled; bulk download Phase 1"},
    {"id": "nws", "name": "National Weather Service (weather & alerts)", "kind": "weather",
     "auth": "none — descriptive User-Agent required", "ttl": "alerts 5m / forecast 1h",
     "license": "US government open data", "status": "server-fetch Phase 1"},
    {"id": "fema", "name": "OpenFEMA disaster declarations", "kind": "disasters",
     "auth": "none", "ttl": "daily",
     "license": "US government open data", "status": "server-fetch Phase 1"},
    {"id": "airnow", "name": "AirNow air quality", "kind": "air-quality",
     "auth": "free key", "ttl": "hourly",
     "license": "AirNow terms", "status": "optional enhancement"},
    {"id": "gtfs", "name": "GTFS transit schedules (agency feeds)", "kind": "transit",
     "auth": "agency public ZIP feeds", "ttl": "per agency (feed validity window)",
     "license": "per-agency (recorded in registry)", "status": "per-town feed URL Phase 2"},
    {"id": "osm", "name": "OpenStreetMap places (self-host extract)", "kind": "places",
     "auth": "none (self-host)", "ttl": "nightly extract rebuild",
     "license": "ODbL — attribution + share-alike duties", "status": "extract pipeline Phase 1 (MAPS.md)"},
    {"id": "parcels", "name": "County parcels & zoning (ArcGIS REST)", "kind": "parcels",
     "auth": "none (public county layers)", "ttl": "county cadence",
     "license": "per-county open data", "status": "ingest spike Phase 1"},
    {"id": "nominatim", "name": "Nominatim geocoding (self-host)", "kind": "geocoding",
     "auth": "none (self-host); public instance is 1 req/s policy-limited", "ttl": "with extract rebuild",
     "license": "ODbL via OSM data", "status": "self-host Phase 1"},
]


@app.get("/api/v1/feeds")
def list_feeds() -> dict:
    return {"feeds": FEEDS, "dataset_version": DATASET_VERSION}


@app.get("/api/v1/location/context")
def location_context(zip: str) -> dict:  # noqa: A002 - API contract name
    ctx = resolve_zip(zip)
    relevance = []
    if ctx["precision"] == "zip5":
        relevance.append(f"A MaiCity instance serves {ctx['city']} in this dataset — if this is home, you are looking at your town.")
    elif ctx["instance_candidates"]:
        names = ", ".join(c["city"] for c in ctx["instance_candidates"])
        relevance.append(f"Nearest seeded MaiCity towns: {names}.")
    else:
        relevance.append("No seeded MaiCity instance for this region yet — MaiCity can start here.")
    relevance.append(
        f"Meeting times in {ctx['timezone']}." if ctx["timezone"]
        else "Meeting times follow the serving town's timezone until a town is matched."
    )
    relevance.append(
        f"{ctx['county']} County help routes surface first in the directory." if ctx["county"]
        else "County-level help routing activates with an exact ZIP match."
    )
    relevance.append(
        f"Parcel Lens uses {ctx['county']} County parcel data when published." if ctx["county"]
        else "Parcel coverage activates with a county match."
    )
    relevance.append(f"Region: {ctx['region']} — seasonal town stories adapt to your seasons.")
    return {"context": ctx, "feeds": FEEDS, "relevance": relevance}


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
