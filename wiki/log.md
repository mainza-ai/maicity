# Wiki log — chronological record

Append-only. One entry per ingest/query/lint/decision:
`## [YYYY-MM-DD] <type> | <Title>` — parse with
`grep "^## \[" wiki/log.md | tail -5`.

## [2026-12-09] decision | Name settled: MaiCity, Apache 2.0, repo mainza-ai/maicity
Docs previously split between "MaiCity" (plan) and "OpenGavel" (README/FOUNDATION). Repo creation settled it; OpenGavel retired (name collision noted).

## [2026-12-09] ingest | Repository foundation (dc4da33, c004848)
Empty GitHub repo initialized with README/FOUNDATION/plan/CONTRIBUTING/LICENSE plus .gitignore, CoC, SECURITY, templates, GitHub Actions CI.

## [2026-12-09] ingest | Experience brainstorm + first prototype (8249f8f)
Five Doors concept, council-loop stepper, citation pops, gavel stamp, budget seesaw — docs/EXPERIENCE.md + prototype/index.html.

## [2026-12-09] decision | Specific pilot city and contact removed from all docs (e84decb)
Project stays grounded on the archetype (small city ~16,000, part-time council, clerk-led) without naming a real city/person in documents.

## [2026-12-09] ingest | Civic social network design (08b11f9)
Graph of civic objects (not followers), per-role homes, designed social norms, Civic Passport, community board — docs/SOCIAL.md.

## [2026-12-09] decision | Relationships-first reframe supersedes ledger-first framing (0f4f964)
Data as traces of relationships; governance as hosts/circles/agreements; serendipity + small hellos in prototype — docs/RELATIONSHIPS.md becomes north star where older docs conflict.

## [2026-12-09] ingest | Village hospitality philosophy (5330476)
Strangers → neighbors → family; Welcome Table panel; 9th passport stamp — RELATIONSHIPS.md §8.

## [2026-12-09] ingest | Help, close by — care routing + child safety layer (d3d6364)
Urgency-sorted routing (911/988/211/Childhelp/CyberTipline/legal-aid), kid mode, sticky Help button — docs/HELP.md.

## [2026-12-09] ingest | Visual standard — dawn scene, Meeting Mode, meaningful motion (126166d)
docs/VISUAL.md: frameable screens, token system, motion budget, brag test. Prototype: SVG town scene + dark chamber theme.

## [2026-12-09] ingest | Frontier visualization thesis (276e359)
Living Constellation + aurora colorfields; every generated element resolves to a person/place/promise — docs/FRONTIER.md.

## [2026-12-09] ingest | GPU-first rendering research (10122d1)
WebGPU compute/bundles/indirect draws (Chrome guide, MDN); PixiJS/Impeller/Rive findings; 24k-particle WebGL2 live demo — docs/GPU.md.

## [2026-12-09] ingest | Spirituality safe-space research (0ea6603)
Pew harassment/avoidance data, GDPR special-category belief data, safeguarding; opt-in plural Quiet Room prototype — docs/SPIRIT.md.

## [2026-12-09] ingest | Tech stack decision (5fe2e27)
Next.js shell · PixiJS tiers · Postgres+ElectricSQL · FastAPI · Docling; spike criteria + revisit triggers — docs/STACK.md. Live WebGPU tier probe in prototype.

## [2026-12-09] ingest | Memory systems + database performance (a6370b3)
Three-memory architecture (civic-temporal/personal/procedural), benchmark-war caveat, town eval as arbiter; PgBouncer/pg_stat_statements/pgvector-now ops — docs/MEMORY.md + temporal scrubber prototype.

## [2026-12-09] create | Wiki instantiated (Karpathy LLM-wiki pattern)
wiki/ created: SCHEMA, index, log, overview, roadmap, sources, concept + entity pages; root AGENTS.md pointer; scripts/wiki_lint.py in CI. This entry is the wiki's birth certificate — backfilled from git history above.

## [2026-12-12] ingest | Lacuna research polish — adaptive taste onboarding
Via lacuna-research MCP: GenUI personalization (κ=0.25 designer disagreement; pairwise EIG onboarding; context-rot warning), Mem0 ADD/UPDATE/DELETE/NOOP ops, LoCoMo observations>logs + temporal wall. Prototype gains 3-choice taste panel (device-only, night choice applies Meeting Mode); docs/MEMORY.md §8 addendum with Lacuna citations.

## [2026-12-12] ingest | Living simulation gamification (Lacuna + web research)
Generative Agents (Park et al.) memory/reflection/planning architecture adapted rules-first; SDT anti-overjustification; OmaStadi/Óvar/@Stake civic-game cases. Two-worlds rule: game never touches Official Record. Prototype gains Living Town tick sim (6 agents, energy economics, emergent feed, interventions) + passport stamp #10 Tend the town — docs/LIVING.md, wiki/concepts/alive-simulation.md.

## [2026-12-12] decision | SimCity corrected: builder, not simulation
User pivot: not a gaming app — residents connect/add/help for real and expand the town's capacity. docs/BUILD.md amends LIVING.md (ABCD asset-mapping research); prototype gains Build panel (place assets, resolve requests, capacity meters from verified placements); wiki/concepts/city-building.md created, alive-simulation amended.

## [2026-12-12] decision | Production language — the application is not a prototype
User directive: never call this a prototype/demo/mock; it's a real application for real people, production-directed. Renamed prototype/ → app/ and wiki/entities/prototype.md → application.md; purged throwaway vocabulary from all current docs/app (Demo City retained as the named practice-town feature); status reframed from pre-code to production-directed (front-end live, services Phase 1) in README/FOUNDATION/CONTRIBUTING/wiki overview. Language rule codified in wiki/SCHEMA.md + AGENTS.md and enforced by wiki_lint check 5. Historical log entries above preserved verbatim (append-only), git history likewise.

## [2026-12-12] ingest | Maps deep research — own-data-first cartography
Google Maps Platform pricing/terms fetched in full (Dynamic Maps $7/1k after 10k free; 2D Tiles 100k free then $0.60/1k; Photorealistic 3D 1k free then $6/1k root requests, 2,500+ cities; no pre-fetch/store/rehost of tiles). Decision: MapLibre GL JS + self-hosted PMTiles town extract + PostGIS parcels as default; Google/Cesium photorealistic as governed enhancement behind budget caps. Prototype gains tappable SVG town map (6 pins) — docs/MAPS.md, wiki/concepts/maps.md.

## [2026-12-12] decision | Free forever — no pricing wall (charter + audit)
User directive elevated: core software free forever; repo-wide pricing audit found the seed in plan.md sustainability. docs/FREE.md charters the rule + PR test and audits every metered dependency (maps, sync, realtime, DB hosting, AI APIs, storage, error tracking, email, auth) to a free self-hosted default with paid only as optional convenience. FOUNDATION principle 3 + README principles amended; prototype footer states it; wiki/concepts/free-forever.md created.

## [2026-12-12] create | Mermaid diagram of everything
wiki/diagram.md: 4 Mermaid diagrams (system overview, council-week loop, data/memory flow, roadmap gates) covering people, app tiers, sync/API/Postgres, three memories, safety gates, and phases. All 4 validated by rendering with @mermaid-js/mermaid-cli to SVG.

## [2026-12-12] decision | Branding: the town is MaiCity — former two-word name retired
User directive: for branding reasons the old town name doesn't stay; "MaiCity" works best. All current docs/wiki/app renamed (50-line audit): entity page demo-city.md → town.md ("MaiCity — the town"), badge/footer/sim copy de-duplicated ("one town, one deployment", "Wake the town"), SCHEMA/AGENTS language rule updated, and wiki_lint check 5 now also bans the retired name. Historical entries above preserve the old wording verbatim (append-only).

## [2026-12-12] ingest | Brand assets placed — logo integrated
User placed `assets/` (milimo_logo.png master + favicon_io set: ico/16/32/apple-touch/android 192+512 — the white/cyan “m” mark on black, same as the repo avatar). Wired in: full favicon set + apple-touch-icon in app head, 192px mark as header brand tile beside the wordmark (⚖️ emoji removed), master logo centered in README masthead. .DS_Store files remain gitignored.

## [2026-12-12] ingest | AI engine settings — plug in any LLM
docs/LLM.md: one OpenAI-compatible contract (base_url+key+model), capability probing, Modes none/local/hosted with egress honesty, maximization levers (town-soul prompt, budgeted observations, Ledger tool-calling, structured briefings, streaming, eval-gated switching, fallbacks, governors). App gains AI Engine panel: mode cards, Ollama/hosted presets, capability toggles, real test-connection probe (local /models, hosted chat ping, CORS-honest errors), device-only persistence, header engine pill + powered-by on Packet Copilot — wiki/concepts/llm-engine.md.

## [2026-12-12] decision | Mobile-first framing — phone portrait is canonical
User directive: most people are mobile-first; frame/target the entire application for a mobile audience. docs/MOBILE.md doctrine (reference low-end Android, bottom thumb-nav, 44px targets, offline/data budgets, test matrix). App gains ≤640px layer: compact header, 2-up doors/steps, shorter canvases/map, 44px targets + 16px inputs, safe-area padding, fixed bottom nav (Home/Doors/Map/Build/Help) replacing the floating Help button on phones, theme-color meta — wiki/concepts/mobile-first.md.

## [2026-12-12] ingest | Lacuna visual-storytelling research — Town Story player
Via lacuna-research MCP (3 searches + 3 get_paper): CANVAS (world-state + visual anchors + QA judge N=3, +21.6% background continuity), Narrative Weaver (director + geometric-decay memory bank, cinematic cuts), PlotCraft (reasoning wall: templates+refinement beat free layout). docs/STORYTELLING.md synthesizes director/anchors/judge pattern for MaiCity; app gains Town Story player (5 chapters, continuity QA line per frame, autoplay manual-first under reduced motion, stamp #11 Watch the week; passport now 11) — wiki/concepts/visual-storytelling.md.

## [2026-12-12] create | Comprehensive implementation plan — open by default
User directive: plan covering every aspect; barrier to entry critical — anybody accesses the entire application at face value, profiles/creation opt-in, open community platform not a secret society. docs/IMPLEMENTATION.md: access tiers (Visitor no-account full public access → guest pseudonym → verified resident without ID uploads → civic roles; only safety gates restrict), per-surface barrier audit table (account/cost/device/language/connectivity), 22-feature inventory, target architecture + data model, workstreams A–H with acceptance criteria, phased timeline with Gates 1–2, safety/legal workstream, global quality gates, pilot playbook, team/funding, top risks, whole-app definition of done. App hero states the no-account promise; wiki/concepts/implementation-plan.md + roadmap pointer added.

## [2026-12-12] ingest | Gap audit + build round — persistence, PWA, search, backend scaffold
Executed audit (inventory: 139KB, 24 sections, 67 buttons, 0 console errors; gaps G1-G14 in docs/REPORT.md). Built: device persistence for stamps/candles/board/build/sim answered; PWA manifest + service-worker offline shell; global search (17 destinations, / shortcut, Esc); FastAPI scaffold v0 (health, LLM settings without key storage, guarded server probe) + Compose (api+Postgres) with 4/4 pytest green; scripts/smoke.py + CI steps (smoke + API tests). IMPLEMENTATION.md §14 re-sequences by wedge value: eval harness + ingestion spike first, ledger/sync parallel, identity tiers pre-pilot.

## [2026-12-12] ingest | Location intelligence — ZIP in, relevant town out
docs/LOCATION.md designs the full pipeline (normalize→validate→exact seed→ZIP3 sectional→region→provider backstop; ambiguity candidates; PO-Box/APO/territory cases; instance discovery for one-town-one-deployment; precision-labeled LocationContext; device-only storage). Built both halves: server resolver in services/api (31-entry seed incl. territories, full ZIP3 state table, instance candidates; 3 new tests, 7/7 green) and app 📍 panel mirroring it offline (relevance card: instance/timezone/county help/parcel/region; maicityZip persistence + clear; same-origin server upgrade). Smoke needles extended — wiki/concepts/location.md.

## [2026-12-12] decision | Play first — visual/interactive over text
User critique: too boring, more text than visual interactive gaming experience. Diagnosis in docs/PLAY.md (documentation-shaped software: prose-first panels, interactivity buried). Doctrine: first interaction <5s, visual area ≥ text area, every feature a verb, week-as-game-loop, depth on tap. Built Week Quest as first grid panel (find citations → time the gavel → lock budget band → clear missions → deliver report; stamp #12 Play the week; passport now 12) and trimmed Quiet Room/LLM/Location/Build intros to captions — wiki/concepts/play-first.md.

## [2026-12-12] decision | App-shell navigation — launcher home, focused views, no endless scroll
User critique: interface forces scrolling to the bottom; needs PlayStation/Netflix/Xbox-style visual interface, iPhone-intuitive, Jobs simplicity. App restructured from long page to shell: default home = hero + tile launcher (12 visual tiles) + Week Quest + Constellation; tiles/bottom tabs open one surface full-screen with ‹ Home view bar; bottom tab bar now on all sizes (floating Help yields); search routes through the view switcher; full scroll survives only behind "Browse everything". Router bug found by screenshot (launcher inner card shared .doors class and got hidden) fixed by scoping selector to #doorsPanel — docs/PLAY.md §6.

## [2026-12-12] ingest | Local data feeds research — public resources with provenance
Deep research (Census ACS bulk-download offline pattern; NWS no-key + User-Agent + cache-friendly; OpenFEMA no-key OData; AirNow free key; GTFS agency ZIPs; Nominatim/Overpass public fair-use → self-host; county ArcGIS parcels): docs/LOCALDATA.md establishes connector registry, shared aggregate cache, TTL/stale-badge doctrine, two-source rule for consequential facts, relevance mapping from LocationContext. Built: GET /api/v1/feeds registry + GET /api/v1/location/context (context+feeds+relevance) with 2 new tests (9/9 green); ZIP card now lists per-feed status/refresh (sample entries offline, server-provided same-origin) — wiki/concepts/local-data.md.

## [2026-12-12] decision | Second audit: traditional-website critique → immersive world home
User audit: still looks like a traditional website, not a frontier interactive world; make it historic. Findings in docs/REPORT.md §8 (document-shaped panels, scroll-depth price of admission, no ambient aliveness in shell). Shipped: home becomes full-bleed world screen — living canvas (90 drift nodes + threads + pointer glow + quest-completion pulse rings) behind aurora/skyline hero at 88svh, launcher becomes horizontal snap-scroll dock, Week Quest pulls up as HUD card overlapping the world, constellation panel leaves home (world canvas *is* the constellation at home). Focused views unchanged; shell-home class scopes the layout. Screenshot-verified desktop + mobile.
