# Gap report — audit, build progress, and what remains

> Executed audit of the running application (Dec 2026), then the build
> round it drove. Evidence is from commands actually run, not opinion.
> Companion: docs/IMPLEMENTATION.md (§14 carries the revised plan).

## 1. Method (all reproducible from the repo root)

- Static inventory: parse `app/index.html` — IDs, anchors, refs, hooks
- Headless Chrome render: console-error scan + screenshots (desktop,
  500px mobile, night mode, panels)
- Local test runs: `scripts/wiki_lint.py`, `scripts/smoke.py`,
  `pytest services/api`, `docker compose config`
- Docs-vs-product diff: every promise in docs/*.md checked against
  what the running app actually does

## 2. Verified current state (before this build round)

- **Front end:** one self-contained file, 139KB, 24 sections, 67
  buttons, 17 inputs, **0 console errors**, 0 duplicate IDs, all
  anchors resolve, all local refs exist. Every panel renders and its
  primary interaction works in-browser.
- **Working client-side:** Five Doors, loop stepper, constellation,
  WebGL2 particle sky + tier probe, temporal memory scrubber, taste
  onboarding (persisted), LLM settings + real connection probe
  (persisted), citation pops, gavel vote → memory/missions, decision
  search, budget seesaw, passport stamps, community board, serendipity
  encounters, welcome table, build grid, town map pins, town story
  player, living sim, help router + kid mode, quiet room.
- **CI:** docs/wiki checks green on every push.

## 3. Gaps found (the report)

### P0 — block real-world use (not thin clients, real blockers)

| # | Gap | Evidence | Impact |
|---|---|---|---|
| G1 | **No backend at all** — no API, DB, sync, auth; all state is per-browser | `fetch(` only in LLM probe; no services/ existed | Data dies with the tab; no multi-user town possible |
| G2 | **No persistence across reload** for stamps, candles, board posts, build placements, sim answers | localStorage appeared in only 3 features | Returning residents lose their town |
| G3 | **No ingestion pipeline** — briefings are hand-authored sample content; no PDF/Docling path exists | No upload input; no extraction code | The wedge (packet→cited briefing) is unproven |
| G4 | **No identity tiers** — visitor/guest/resident/roles are designed (IMPLEMENTATION §2), unimplemented | No auth code anywhere | Contributions can't be accountable yet |
| G5 | **No realtime/live capture** — meeting mode is a single-user rehearsal | WebSocket count: 0 | Live Meeting Mode (Phase 2 core) absent |
| G6 | **No real map data** — SVG rehearsal town; no PMTiles/PostGIS/parcels | No map provider code | Parcel Lens & accurate representation unbuilt |
| G7 | **No eval harness** — town eval set is designed, not built | No eval code/data in repo | Model/pipeline changes are ungated (LLM.md §3 violated by absence) |

### P1 — important, not blocking the wedge

| # | Gap | Evidence |
|---|---|---|
| G8 | No PWA install/offline shell (claimed in STACK.md, absent) | manifest/serviceWorker count: 0 |
| G9 | No global search/navigation except scroll | 24 sections, no finder |
| G10 | No i18n framework — all strings hardcoded English | No i18n code; translation is a founding principle |
| G11 | No automated browser tests (only static lint); a11y unmeasured | CI had no app test step |
| G12 | Decision Memory/Help directory content is sample arrays | Hardcoded JS arrays |
| G13 | GPU flagship tier unbuilt (constellation is Canvas2D, 16 nodes) | No WebGPU compute code; tier probe only |
| G14 | No notifications, reminders, or follow-up loops (help/missions) | No scheduling code |

### P2 — enhancements once core is real

Voice narration for Town Story · decision nebulae · candidate+judge
generation (CANVAS N=3 on flagship tier) · 3D flyovers ·
time-banking ledger UI · taste-profile server sync (opt-in) ·
presenter/chamber mode polish · animated transitions between chapters.

## 4. Built this round (directly from the gaps)

- **Persistence everywhere (G2):** passport stamps, candle wall,
  community-board posts, build-grid placements/resolutions, and sim
  answers now persist in localStorage (per-feature keys, house style).
- **PWA offline shell (G8):** `app/manifest.webmanifest` (icons from
  the placed assets, theme color) + `app/sw.js` cache-first shell,
  registered only on http(s) with graceful failure.
- **Global search (G9):** 🔍 header button (and `/` shortcut) →
  filterable index of 17 destinations, keyboard-operable, Esc closes.
- **Backend scaffold v0 (G1, first slice):** `services/api` FastAPI —
  `/health`, LLM settings GET/POST (key never returned/stored),
  server-side `/llm/test` probe with SSRF-light guard; `docker-compose.yml`
  (api + Postgres 17 with healthchecks); Dockerfile. **4/4 pytest green**,
  `docker compose config` valid.
- **Smoke harness (G11, partially):** `scripts/smoke.py` in CI —
  ID uniqueness, anchors, refs, manifest/SW presence, persistence hooks.
- **CI upgrades:** API tests + smoke run on every push.

## 5. Metrics: before → after this round

| Metric | Before | After |
|---|---|---|
| App size | 139,063 B | 148,291 B (+search/persistence) |
| Persisted features | 3 (taste, LLM, memory-pref) | 8 (+stamps, candles, board, build, sim) |
| PWA installable/offline | No | **Yes** (manifest + SW) |
| Backend endpoints | 0 | 4 (health, settings ×2, test) |
| Automated tests in CI | lint only | lint + smoke + 4 API tests |
| Console errors (headless) | 0 | 0 |
| Global findability | scroll only | Search (17 destinations) |

## 6. What remains, honestly

The P0 list is the Phase-1 roadmap (IMPLEMENTATION §14 now sequences
it): ledger schema + sync (G1/G5), ingestion spike + eval harness
(G3/G7 — the wedge's true critical path), identity tiers (G4),
MapLibre/PMtiles/PostGIS spike (G6), WebGPU compute constellation
(G13). Nothing in P0 is a redesign — every gap was already designed
for in the briefs; they are *unbuilt*, which is different from *broken*.
The front end they will plug into is verified working today.

## 7. Recommendation

Sequence strictly by wedge value: **eval harness + ingestion spike
first** (they de-risk everything downstream), ledger/sync in parallel,
identity tiers just before the pilot (not before), maps spike when
Parcel Lens becomes the asked-for moment. Details: IMPLEMENTATION.md §14.

## 8. Second audit (2026-12-12): "traditional website" critique

Executed re-audit (screenshots at desktop + 500px): even after the
app-shell/launcher round, home still opened with a text hero, a card
grid, and stacked panels — legible, but *document-shaped*. Findings:

- **Scroll depth remains the price of admission:** quest + constellation
  stacked below the launcher meant the "world" was still a page.
- **Panels render as cards in a column** — each surface is a bordered
  rectangle of prose; the frontier visuals existed but were *inside*
  documents, not *the world itself*.
- **No ambient aliveness in the shell:** nothing moved unless you
  opened a specific panel; readiness/energy had to be discovered.

**Transformation shipped this round:** home is now an immersive world
screen — a full-bleed living canvas (90 drifting constellation nodes
+ threads + aurora behind the skyline, pointer-reactive, quest
completion fires a pulse ring through it) filling 88svh; the launcher
is a horizontal snap-scroll dock of glass tiles overlaid at its base;
Week Quest pulls up as a HUD card overlapping the world; the
constellation *panel* leaves home (it lives in its focused view and
in the world canvas itself). Home scroll is now ~2 viewports to
footer, and the first thing a resident sees is the town, alive —
not an article about it. Remaining honest gap: focused views are
still panel-shaped (Phase-2 work: canvas-first surfaces per view,
per PLAY.md §5) — but the front door is now a world, not a website.
