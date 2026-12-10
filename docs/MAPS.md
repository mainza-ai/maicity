# Maps: an accurate, living visual representation of the town

> Deep research, December 2026 (Google Maps Platform pricing + 3D Tiles
> docs read in full; MapLibre/Cesium/parcel-GIS sources inline).
> Question: how do we render *our* town — streets, parcels, assets,
> requests, people — above-and-beyond beautifully, accurately, and
> affordably on a small town's budget and hardware?

## 1. TL;DR recommendation

**Own-data-first mapping; Google as an optional enhancement, never the foundation.**

- **Renderer:** MapLibre GL JS (open-source, GPU vector tiles, BSD) with a
  **self-hosted PMTiles extract of the town** (single file, served from
  the town's own box/S3, offline-capable) styled in our civic-dawn
  tokens — Day *and* Meeting-Mode styles from one data source.
- **Spatial database:** **PostGIS** in the town's Postgres — boundary,
  parcels, zoning, assets, requests — so "what's within 500 m of this
  parcel?" is one temporal-aware query (ties to MEMORY.md).
- **Google layers (optional, budgeted):** Dynamic Maps / Places /
  Geocoding where they pay; **Photorealistic 3D Tiles via CesiumJS**
  only as a flagship "flyover" moment, only where coverage exists,
  only behind a strict root-request budget governor.
- **Application today:** a hand-drawn SVG town with tappable pins —
  proves the interaction model with zero keys, zero cost, offline.

Why not Google-first? §§2–3: the pricing shape, the coverage gap for
small towns, and — decisively — terms that forbid storing/caching
tiles, which conflicts with our local-first/offline requirements.

## 2. Google Maps Platform: what it offers (and costs)

From Google's global pricing list (fetched in full):

| SKU | Free | Then (per 1,000) | Notes for us |
|---|---|---|---|
| Dynamic Maps (JS) | 10,000 loads/mo | $7.00 → tiers down | The familiar interactive map; per-*load* billing |
| Embed | **Unlimited** | — | Free, but limited customization; fine for simple public embeds |
| 2D Map Tiles API | 100,000 req/mo | $0.60 | Cheap at town scale; tiles streamed, not storable |
| Street View Tiles | 100,000 req/mo | $2.00 | "Walk the street" dignity for parcel views |
| **Photorealistic 3D Tiles** | **1,000 root req/mo** | **$6.00** | Billable event = *root tileset request*; renderer session tokens allow ~3h of tile requests per root before re-request |
| Places Nearby/Text Search (Pro) | 5,000/mo | $32.00 | Expensive — never loop server-side; IDs-only tiers are free |
| Geocoding | 10,000/mo | $5.00 | Fine at town scale; cache rules apply (§3) |
| Elevation | 5,000/mo | $5.00 | Flood/river views for Parcel Lens |

**Worked photorealistic example:** 5,000 flyover sessions/mo ≈
(5,000−1,000) × $6/1,000 = **$24/mo**; 20,000 sessions ≈ **$114/mo**.
For a town that must run on $5–10/mo total, that's a *governed
feature*, not a basemap — hence budget alerts, quota caps, key
restrictions (HTTP-referrer/IP), and session reuse are launch
requirements (§5), and why it sits behind our provider interface.

**Coverage cliff:** Photorealistic 3D Tiles cover "over 2,500 cities
across 49 countries" (Google/Cesium). A small pilot town may simply
not be covered — §5 makes a coverage check the first spike step, and
the design must degrade gracefully where the mesh doesn't exist.

## 3. The terms constraint (this decides the architecture)

Google Maps Platform Terms (fetched): customers will not
"pre-fetch, index, store, reshare, or rehost Google Maps Content
outside the services"; caching is allowed only as expressly permitted
(e.g. lat/lng from Routes for up to 30 days); attribution must be
displayable by the renderer (CesiumJS ≥1.91 / Cesium for Unreal ≥1.12
for photorealistic). Practical consequences:

- **No offline tile packs from Google** — meeting-room dead zones and
  low-connectivity residents can't be served Google tiles from our box.
- **No baking Google imagery into our own datasets** or long-term caches.
- EEA terms changed in 2025 (some Tiles content no longer returned) —
  another reason the provider is swappable by design.

None of this makes Google unusable — it makes it a *streamed
enhancement layer*, with our own data underneath guaranteeing the
map still works offline, forever, on the town's terms.

## 4. The open stack that goes above and beyond

- **MapLibre GL JS** — BSD-licensed, GPU-accelerated vector-tile
  rendering, globe/3D-building support maturing fast (v5 globe mode).
  The renderer is free; costs live in tiles/style hosting, which for
  one town are near-zero (§5). Fully styleable: our dawn tokens,
  night mode, capacity choropleths, temporal layers.
- **PMTiles** — a single-file tile archive for a town-sized extract
  (build with Planetiler/Tilemaker-class tooling from OSM): served
  statically, range-requested, cacheable in service workers for
  genuine offline use. Extract size for a small town: megabytes.
- **deck.gl** (on MapLibre) — GPU data layers: trips/flow between
  people and places, heatmaps of requests, extruded capacity — the
  frontier-visualization layer, fed by our Ledger.
- **CesiumJS + 3D Tiles** — when we *do* go 3D: render Google
  photorealistic (governed, §2) *or* our own 3D Tiles generated from
  OSM buildings + county LiDAR/footprints (self-hostable, cacheable,
  no per-session meter). Same renderer, town-owned mesh.
- **Parcel/zoning data (the accuracy layer no basemap has):** US
  counties publish parcel polygons and zoning via ArcGIS REST
  FeatureServers (GeoJSON/PBF query formats) and open-data portals —
  this is plan.md's Parcel Lens data reality ("county GIS in a dozen
  formats"). Ingest to PostGIS at install; refresh on the county's
  cadence; display decisions-relevant attributes (zoning, permits,
  history) and default-hide owner personal details beyond what's
  already public record necessity.
- **Geocoding:** self-hosted Nominatim for town addresses (offline,
  free) with Google Geocoding as an accuracy backstop under its
  caching rules.

## 5. Architecture & cost governance

```
PostGIS (town box) ── parcels, zoning, boundary, assets, requests
        │
        ├──> PMTiles extract (nightly build, town styles: Dawn / Meeting)
        │       └── MapLibre GL JS (+ deck.gl layers)  ← default renderer
        ├──> CesiumJS ── own 3D Tiles (buildings/LiDAR) or
        │                Google photorealistic (governed, §2)
        └──> Google JS API (optional): Places IDs-only, Embed (free),
             Dynamic Maps behind budget alerts + quota caps
```

Governance rules: API keys server-side-proxied/restricted; monthly
budget alerts at 50/80/100%; root-request budget for 3D (e.g. flyover
is a *button*, not ambient); every map surface degrades to our tiles
with zero feature loss on the data side. Spike checklist (Phase 1):
(1) photorealistic coverage for the pilot bbox? (2) PMTiles build
time/size for the town extract? (3) custom style parity Day/Night?
(4) one county parcel layer ingested + Parcel Lens query test?
(5) load test: 1.5M tile requests/mo cost on chosen tile host.

## 6. Above-and-beyond differentiators (only possible own-data-first)

- **Temporal map scrubbing** — zoning/parcels/assets *as of* a year,
  wired to MEMORY.md temporal facts ("show the riverfront in 2022").
- **Coverage-gap cartography** — BUILD.md capacities rendered as
  honest choropleths; dark blocks are the call to action.
- **Constellation-on-map** — people/place/promise pins (the application's
  town panel) become deck.gl layers on real streets.
- **Meeting-night flyover** — chamber screen orbits the actual
  agenda-item parcels in 3D while the vote happens next door.
- **Print/PDF town atlas** — the fridge-card's cartographic cousin:
  one beautiful page per season, straight from the same styles.

## 7. Sources

- Google Maps Platform pricing (global list, fetched) — https://developers.google.com/maps/billing-and-pricing/pricing
- Photorealistic 3D Tiles docs + CesiumJS sample — https://developers.google.com/maps/documentation/tile/3d-tiles
- Map Tiles API policies / caching — https://developers.google.com/maps/documentation/tile/policies
- Google Maps Platform Terms (no pre-fetch/store/rehost) — https://cloud.google.com/maps-platform/terms
- MapLibre GL JS — https://maplibre.org ; MapTiler MapLibre docs — https://docs.maptiler.com/maplibre
- Cesium photorealistic partnership/coverage — https://cesium.com/blog/2023/05/10/cesium-partners-with-google-maps-platform
- County parcel/zoning ArcGIS REST examples — e.g. services.arcgis.com parcel FeatureServer; York County zoning layer (GeoJSON/PBF)
