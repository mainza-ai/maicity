# Local data feeds — public resources, relevant & accurate

**Every surface pulls from named public sources with provenance**
(source + retrieved-at + freshness TTL, stale badges visible).
Free-first per [free-forever.md](free-forever.md): bulk-downloaded
datasets served offline beat metered APIs everywhere possible.

## Registry (researched Dec 2026)

Census ACS (free key, bulk/offline; ZCTA≠ZIP labeled) · NWS weather &
alerts (no key, User-Agent required, cache-friendly) · OpenFEMA
declarations (no key, county join) · AirNow (free key, optional) ·
GTFS agency feeds · OSM self-host extract (ODbL duties) ·
county parcels/zoning ArcGIS REST · self-host Nominatim
(public instance is rate-limited by policy).

## How relevance composes

LocationContext (see [location.md](location.md)) × feed cache
(shared Postgres cache, never per-user logs) → county-first help,
timezone-correct times, parcel layer selection, seasonal framing —
each with its *because you're in…* reason and freshness state.

## Built now

Server: `GET /api/v1/feeds` registry + `GET /api/v1/location/context`
(context + feeds + relevance notes), 9 API tests total. App: ZIP
result card lists per-feed status/refresh (sample entries labeled
offline; server-provided when same-origin). Live fetching per
connector is Phase 1–2 behind these exact shapes.

## Connections

- [maps.md](maps.md) — parcels/tiles substrate these feeds land on
- [memory-systems.md](memory-systems.md) — cache is aggregate, never personal surveillance
- [help-and-care.md](help-and-care.md) — directory is the human-maintained feed

## Sources

`docs/LOCALDATA.md` (canonical research + architecture).
