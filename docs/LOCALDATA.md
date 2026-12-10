# Local data feeds: public resources, relevant & accurate

> Deep research (Dec 2026) on pulling local/public data so MaiCity
> presents information relevant to *where you live* — accurately,
> with provenance, mostly free. Companion: docs/LOCATION.md (ZIP
> resolution), docs/MAPS.md (parcels/tiles), docs/FREE.md (no required
> paid APIs — every feed below has a free/self-hosted path).

## 1. The feed architecture (one pattern for all sources)

```
Connector (per source) ──► Normalized record (source, retrieved_at,
    │                        expires_at, license, raw_hash)
    ▼
Feed cache (Postgres, shared across residents — never per-user logs)
    │
    ▼
Relevance composer: LocationContext (ZIP→county/region) × feeds
    │
    ▼
Surfaces: ZIP result card · Help directory · Parcel Lens · Town Story
    · Meeting pages (weather/alerts banner) · Build coverage map
```

Non-negotiables: **provenance on everything** (source + retrieved_at +
TTL shown or one tap away; stale data gets a visible "stale" badge,
never silent freshness), **aggregate caching** (one fetch serves the
town; per-resident query logs are not kept beyond 30-day ops privacy
window), **graceful absence** (a feed being down degrades a card to
"unavailable — try the phone number," never a broken page).

## 2. Connector registry (researched)

| Feed | Gives | Auth / cost | Refresh cadence | License / terms gotcha |
|---|---|---|---|---|
| **US Census ACS 5-yr** (ZCTA demographics, housing, income, education) | Who lives here, housing stock, broadband proxies for equity mapping | Free API key; **bulk-download once, serve offline** (best practice pattern) | Annual release; cache 1 yr | ZCTA ≠ ZIP exactly (areas vs delivery routes) — label precision honestly; MOEs exist on estimates |
| **NWS API** (weather.gov) | Forecasts, active alerts, observations by gridpoint/latlon | **No key**; descriptive `User-Agent` required (403 without) | Alerts ~5 min, forecast ~1 h (cache-friendly by design) | US gov open data; plan a polite UA + contact |
| **OpenFEMA** Disaster Declarations v2 | County disaster history + assistance programs since 1953 | **No key/subscription**; OData `$filter/$select/$top` | Daily | Join key = disaster number; county = `designatedArea` |
| **AirNow** | AQI current/forecast by ZIP/latlon | Free key | Hourly | Optional enhancement; NWS smoke/haze covers some need free |
| **GTFS Static** (+ optional GTFS-RT) | Transit stops/routes/schedules for agencies near the user | Public agency ZIP feeds, no login by spec | Per agency; datasets ≤7 days ahead | Per-agency licenses vary — registry records each feed's terms |
| **OpenStreetMap extract** (places, amenities, buildings) | POIs, addressing substrate for PMTiles (MAPS.md) | Free; **self-host extract** for production | Nightly planet/extract rebuilds | **ODbL**: attribution + share-alike on derived data — legal review in Phase 1 |
| **Nominatim** (self-host) | Geocoding ZIP→centroid reverse/forward | Free self-host; public instance = 1 req/s + referer policy | Build with extract | Public instance is *not* for production load — self-host is the plan |
| **County parcels/zoning** (ArcGIS REST, GeoJSON/PBF) | Parcel Lens truth layer | Public county layers, varies | County cadence (often daily–weekly) | Formats vary by county ("a dozen formats", plan.md); owner PII minimized per MAPS.md §4 |
| **211 / library / clinic directories** | Everyday help (HELP.md) | Human-maintained by hosts (the directory *is* the connector) | Monthly verification | No API needed; the care circle is the source |

## 3. Relevance mapping (context → surfaces)

| LocationContext field | Drives |
|---|---|
| county | Help directory county-first ordering; FEMA declaration history card; parcel layer selection; sheriff vs city police non-emergency entry |
| timezone | All meeting/event times; Quiet Room quiet-hours suggestion |
| lat/lon centroid (labeled approximate) | NWS gridpoint forecast/alerts; AirNow nearest monitor; GTFS agencies within radius; map centering |
| ZIP3/region | Census ACS demographics profile ("your area at a glance"); seasonal town-story framing; nearest seeded instances |
| precision class | How much to assert: exact → county resources; region → "nearest full data" honesty + manual city/county picker |

## 4. Accuracy doctrine

- **Two-source rule for consequential facts** (emergency contacts,
  declarations in force): primary feed + host verification stamp.
- **Estimates carry their uncertainty:** ACS values display vintage +
  "estimate" labeling; ZCTA≠ZIP explained in one plain sentence.
- **Alerts are life-safety:** NWS alerts render with issued/expires
  verbatim from the feed; stale alert (>expires) is removed, not faded.
- **Freshness SLA per feed** = its registry TTL; the composer badges
  anything past TTL "last checked …" and queues refresh.

## 5. Implementation (built this round)

- **Server:** `GET /api/v1/feeds` (registry metadata: id/name/kind/
  auth/ttl/license/status) and `GET /api/v1/location/context?zip=`
  (resolved context + relevant feeds + relevance notes) in
  `services/api` — deterministic from the seed dataset; live fetching
  lands per-connector in Phase 1 behind the same shapes.
- **App:** the ZIP result card now lists live-feed statuses for the
  area (sample entries labeled as such offline; server-provided when
  served same-origin), each with refresh cadence.
- **Tests:** registry completeness + context endpoint (7→10 API tests).

## 6. Roadmap

1. **Phase 1:** Census bulk-download into Postgres (ZCTA table);
   NWS alerts/forecast server fetch with UA + cache TTLs; FEMA county
   history card. Eval: spot-check 10 ZIPs against source sites.
2. **Phase 2:** county parcel ingest (one county), GTFS agency
   registry near pilot, Nominatim self-host extract, AirNow optional.
3. **Phase 3:** per-state offline packs (ZIP dataset + ACS slice +
   town PMTiles), freshness dashboard for hosts, source-health CI.

## Sources

- Census ACS 5-year + ZCTA guidance — census.gov/data/developers/data-sets/acs-5year.html ; api.census.gov/data/2023/acs/acs5/examples.html
- NWS API (User-Agent requirement, cache-friendly) — weather.gov/documentation/services-web-api
- OpenFEMA API (free, no key, OData) — fema.gov/openfema-api-terms-conditions ; fema.gov/api/open/v2/DisasterDeclarationsSummaries
- Nominatim usage policy (1 req/s public; self-host recommended) — operations.openstreetmap.org/policies/nominatim
- GTFS Schedule overview — gtfs.org/documentation/overview ; developers.google.com/transit/gtfs
- Repo: docs/MAPS.md (parcels/tiles), docs/LOCATION.md (resolution), docs/FREE.md (audit rule)
