# Maps — the town, accurately drawn, own-data-first

**Renderer: MapLibre GL JS over self-hosted PMTiles** (town extract,
offline-capable, styled in civic-dawn + Meeting-Mode tokens), fed by
**PostGIS** (boundary, parcels, zoning, assets, requests) in the town's
own Postgres. Google is an *optional budgeted enhancement*, never the
foundation — its terms forbid storing/caching tiles, which conflicts
with offline-first, and its photorealistic 3D costs $6/1k root
requests after only 1,000 free, covering 2,500+ cities that may not
include a small pilot town.

## Why this stack

- **Accuracy:** county parcel/zoning data via ArcGIS REST (GeoJSON/PBF)
  is the layer no basemap sells — it's Parcel Lens (plan.md Pain 8).
- **Cost shape:** town-scale PMTiles ≈ megabytes, zero marginal cost;
  Google 2D tiles are cheap (100k free/mo) but streamed-only;
  photorealistic 3D is governed per-session (§2 of source doc).
- **Above-and-beyond only own-data enables:** temporal map scrubbing
  (town as-of any year), coverage-gap choropleths from BUILD.md
  capacities, constellation pins on real streets, meeting-night
  3D flyovers (own 3D Tiles from buildings/LiDAR, or Google's where
  covered), printable seasonal atlas.

## In the application

Hand-drawn SVG Demo City with six tappable pins (library, welcome
host, riverfront, Elm St request, bench, tool library) — the
interaction model, zero API keys.

## Connections

- [city-building.md](city-building.md) — pins here are that panel's blocks, placed
- [memory-systems.md](memory-systems.md) — temporal layers ride the same facts
- [gpu-rendering.md](gpu-rendering.md) — deck.gl/Cesium are GPU-tier consumers

## Sources

`docs/MAPS.md` (Google pricing/terms fetched in full; MapLibre, Cesium, parcel-GIS sources).
