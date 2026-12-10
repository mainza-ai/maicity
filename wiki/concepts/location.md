# Location intelligence — ZIP in, your town out

**Enter a ZIP code; MaiCity responds with data relevant to that place:**
town-instance routing, timezone-correct times, county-first help,
parcel coverage, seasonal framing — with precision honestly labeled.

## Pipeline (no shortcuts)

Normalize (ZIP+4→ZIP5, leading zeros) → validate → exact seed match
(`zip5`) → ZIP3 sectional region (`zip3-region`) → first-digit region
(`zip1-region`) → provider backstop server-side (self-host Nominatim →
Google optional, TTL-cached per terms). Ambiguous ZIPs return
candidates for the user to disambiguate — never a silent guess.

**Privacy:** ZIP-level only, device-only storage by default, one-tap
clear, no GPS/IP surprise, never combined with belief/health/minor
data. Coordinates are labeled centroids, never a person's location.

## Built now

- **Server:** `POST/GET /api/v1/location/resolve` in services/api —
  31-entry seed dataset (incl. territories), full ZIP3 state table,
  instance candidates; 3 new tests (exact, leading-zero, ZIP+4/prefix, invalid).
- **App:** 📍 panel (prominent, after the town map) mirroring the
  resolver offline; relevance card renders instance/timezone/county/
  parcel/region lines; persists ZIP on device (`maicityZip`); upgrades
  from the town server when served same-origin.

## Connections

- [maps.md](maps.md) — PostGIS parcels + PMTiles this context selects into
- [memory-systems.md](memory-systems.md) — temporal facts are place-scoped by this context
- [help-and-care.md](help-and-care.md) — county-first routing is a relevance output

## Sources

`docs/LOCATION.md` (canonical design), `services/api/main.py` (resolver).
