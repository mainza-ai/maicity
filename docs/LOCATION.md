# Location intelligence: ZIP code in, relevant town out

> Design + implementation of location-aware MaiCity. A resident types
> a ZIP code; the application responds with data relevant to *their*
> place — their town instance, county resources, parcel coverage,
> timezone-correct meeting times — with precision honestly labeled
> and privacy preserved. No shortcuts: this is a resolution pipeline,
> not a lookup div.

## 1. Principles

1. **ZIP in, town out.** The unit of relevance is the *place*: town
   instance, county, region — never a person's exact address.
2. **ZIP-level only by default.** No GPS, no IP geolocation surprise,
   no precise-location collection from anyone (and none at all from
   minors beyond what they type). Stored **device-only** unless the
   resident opts into account sync; clearable in one tap.
3. **Precision is displayed, never implied.** A ZIP centroid is an
   approximation — every answer carries its precision class
   (`zip5` exact-seed · `zip3` sectional · `zip1` region · `provider`)
   and the UI says what that means.
4. **Graceful degradation.** Exact ZIP unknown → prefix geography →
   region → manual city/state entry. The town record works at every step.
5. **Free forever applies** (docs/FREE.md): the default dataset is
   bundled/self-hosted; paid geocoders are optional backstops behind
   the same interface, with their caching terms honored (§6).

## 2. The resolution pipeline

```
ZIP(+4) input
  → normalize (strip, ZIP+4 → ZIP5, preserve leading zeros as text)
  → validate (5 digits; reject ZIP-shaped nonsense with a human error)
  → exact seed match?  ──yes──► LocationContext(precision: zip5)
  → ZIP3 sectional match? ──yes─► LocationContext(precision: zip3-region)
  → first-digit region ────────► LocationContext(precision: zip1-region)
  → provider backstop (server): self-hosted Nominatim → Google Geocoding
       (only in the real deployment; results normalized + TTL-cached)
  → ambiguity: ZIPs crossing city/county lines return candidates;
       user picks city/county (never silently guesses the wrong town)
```

**LocationContext** (the single contract everywhere):
`{zip5, city?, state?, county?, region, lat?, lon?, timezone?,
precision, source, candidates[]}` — coordinates are *centroids for
display*, always labeled approximate, never used to pinpoint a person.

Special cases handled explicitly: leading-zero ZIPs (007xx PR, 00501),
ZIP+4 input, PO-Box-only ZIPs (flagged `po_box: true` — meeting/parcel
relevance downgraded, mailing relevance kept), APO/FPO military ZIPs,
territories (PR/GU/VI/AK/HI in seed + prefix tables), newly created or
retired ZIPs (dataset refresh cadence, §5).

## 3. What the answer drives (relevance engine)

Given a LocationContext, the app personalizes *by relevance, with
reasons shown* ("because you're in 10001"):

| Signal | Personalization |
|---|---|
| Instance match | Route to *your* town's MaiCity deployment (one town, one instance); if none serves this ZIP yet, show nearest instances + "start MaiCity for your town" path |
| Timezone | All meeting times render in the resident's zone, labeled |
| County | Help directory surfaces *that county's* resources first (sheriff non-emergency, legal aid, crisis mobile team, food/housing); Parcel Lens uses that county's parcel layer when published |
| City/state | Local observance calendar hints (opt-in layer tiptoeing per SPIRIT.md), school-district/trusted-grown-up network for kid mode |
| Region | Seasonal/climate framing for town story and build requests (snow route vs hurricane season), language defaults offered (never imposed) |
| Precision | Low precision → honest copy + manual city/county picker instead of fake specificity |

Ranking is explainable: distance (centroid-to-centroid, labeled
approximate), same county > same region > elsewhere; no engagement
optimization, no belief inference, no ad targeting — ever.

## 4. Instance discovery (the one-town-one-deployment key)

Each deployment registers its served ZIP ranges in a public instance
registry (town-operated endpoint later; bundled seed now). Lookup:
exact ZIP match → own instance; ZIP3/county match → that county's
towns; else nearest by centroid distance with the distance labeled
approximate. "Start MaiCity here" is a first-class outcome, not a
dead end — the map of towns grows by towns wanting in.

## 5. Dataset & refresh (no shortcuts on data quality)

- **Bundled seed** (this commit, client + server): ~30 well-known ZIPs
  across every region incl. territories, with city/state/county/
  centroid/timezone — enough to demo every precision class honestly.
- **ZIP3 sectional table**: all 50 states + PR by prefix range
  (approximate by construction, labeled `zip3-region`).
- **Production dataset:** USPS-style ZIP database or Nominatim extract
  procured/built per deployment, **refreshed quarterly**, versioned
  (`dataset_version` in every response), packaged as per-state files
  (~small) so devices cache only their region (offline-first, MOBILE.md).
- Single-source rule: JS and Python copies are generated from one
  dataset file in Phase 1 — drift between them is a bug class the
  smoke tests watch for (see §7).

## 6. Provider backstops & caching law

Server chain: bundled seed → self-hosted Nominatim (ZIP query) →
Google Geocoding (optional, budgeted per MAPS.md governance).
Cache normalized results with the provider's TTL (Google lat/lng
caching is terms-limited — we cache *our normalized context* per its
rules and record `source`+`cached_at` in every response). Keys stay
server-side; the browser never holds a Google key (FREE.md audit).

## 7. Privacy & safety

ZIP stored **device-only by default** (`localStorage`, clearable in
one tap — built); account sync only via the opt-in personal memory
(MEMORY.md §1). ZIP is a quasi-identifier: never combined with belief/
health/minor data, never sold/inferred for ads, never used to target
minors with location precision. Server logs retain ZIP5 + timestamp
for cache ops only, aggregated after 30 days. No IP-based location
-correction without explicit tap ("use my approximate region" is a
button, not a default) — and even then only region-level.

## 8. API contract (implemented in services/api)

`POST /api/v1/location/resolve {zip}` and `GET …?zip=` →
`LocationContext + {dataset_version, cached_at, instance_candidates[]}`.
Errors are human sentences (400 with guidance), never stack traces.
The client in `app/` mirrors the resolver offline (seed + prefix) and
prefers the server answer when served same-origin — one contract,
two runtimes, offline-first.

## 9. Roadmap

1. **Now:** seed dataset (client+server), pipeline, ZIP UI with
   relevance card + clear-location, device-only persistence, tests.
2. **Phase 1:** dataset single-source generation, quarterly refresh
   job, instance registry endpoint, county-availability matrix for
   Parcel Lens/help routing, ambiguity candidate picker UI.
3. **Phase 2:** Nominatim self-host backstop, per-state offline packs,
   temporal ZIP changes (a ZIP's city naming over time), multilingual
   place names.

## Sources

Repo: docs/MAPS.md (PostGIS/parcel layer), docs/MEMORY.md (temporal
facts), docs/FREE.md (no required paid APIs), docs/MOBILE.md
(offline/reference device). ZIP geography: USPS sectional-center
structure (ZIP3 prefixes) as public knowledge; seed centroids are
approximate label points, marked as such in every response.
