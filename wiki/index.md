# Wiki index — MaiCity's compiled knowledge

> Content catalog (Karpathy pattern: read this first, then drill in).
> Maintained on every ingest. Schema: [SCHEMA.md](SCHEMA.md) ·
> Chronology: [log.md](log.md) · Lint: `python3 scripts/wiki_lint.py`

## Start here

- [overview.md](overview.md) — MaiCity in one page: north star, status, stack-in-one-line
- [diagram.md](diagram.md) — everything, drawn: system overview, council-week loop, data/memory flow, roadmap gates (4 Mermaid diagrams)
- [roadmap.md](roadmap.md) — phases, gates, spikes, open decisions
- [sources.md](sources.md) — every raw source (repo docs + external research)

## Concepts

- [concepts/relationships-first.md](concepts/relationships-first.md) — people, flow & serendipity over schemas; data as relationship traces; hosts & circles
- [concepts/village-hospitality.md](concepts/village-hospitality.md) — strangers → neighbors → family; welcome before information; the table is the interface
- [concepts/social-graph.md](concepts/social-graph.md) — graph of motions/places/questions (not followers); designed norms; productivity metrics
- [concepts/trust-and-citation.md](concepts/trust-and-citation.md) — cite-or-silence, brief-don't-decide, humans own the record, legal guardrails
- [concepts/frontier-visualization.md](concepts/frontier-visualization.md) — generative art where every element resolves to a person/place/promise
- [concepts/gpu-rendering.md](concepts/gpu-rendering.md) — WebGPU flagship / WebGL2 / calm tiers; bundles, compute, adaptive governor
- [concepts/memory-systems.md](concepts/memory-systems.md) — civic-temporal vs personal vs procedural memory; pgvector-now; town eval as arbiter
- [concepts/local-first-data.md](concepts/local-first-data.md) — Postgres canonical + ElectricSQL/PowerSync spike; writes API-mediated
- [concepts/help-and-care.md](concepts/help-and-care.md) — urgency-sorted help routing + protected child layer (911/988/211/Childhelp/legal aid)
- [concepts/spiritual-safety.md](concepts/spiritual-safety.md) — opt-in plural Quiet Room; belief never inferred/stored/targeted; gated launch
- [concepts/alive-simulation.md](concepts/alive-simulation.md) — living mirror sim (agents, seasons, energy economics); game never touches the official record
- [concepts/city-building.md](concepts/city-building.md) — SimCity corrected: real assets/requests/skills expand town capacity block by block
- [concepts/maps.md](concepts/maps.md) — own-data-first cartography: MapLibre+PMTiles+PostGIS parcels; Google 3D as governed enhancement
- [concepts/free-forever.md](concepts/free-forever.md) — no pricing wall: core runs complete on a $5 VPS with zero paid APIs required; every meter audited to an optional enhancement
- [concepts/llm-engine.md](concepts/llm-engine.md) — plug in any OpenAI-compatible LLM (local/hosted/none); capability probing, eval-gated switching, budgeted memory injection
- [concepts/mobile-first.md](concepts/mobile-first.md) — phone portrait is canonical: bottom thumb-nav, 44px targets, offline packs, low-end reference device budgets
- [concepts/location.md](concepts/location.md) — ZIP in, relevant town out: resolution pipeline (exact→prefix→provider), precision labels, device-only storage, instance discovery
- [concepts/local-data.md](concepts/local-data.md) — public local-data feeds with provenance: Census/NWS/OpenFEMA/GTFS/OSM/parcels, TTLs, free-first connectors
- [concepts/visual-storytelling.md](concepts/visual-storytelling.md) — continuity-first narrative: world-state anchors + QA judge (CANVAS/Narrative Weaver/PlotCraft via Lacuna); Town Story player built
- [concepts/play-first.md](concepts/play-first.md) — visual/interactive over text: Week Quest playable loop leads the app; first interaction <5s doctrine
- [concepts/implementation-plan.md](concepts/implementation-plan.md) — the full build plan: access tiers (visitor-first, opt-in profiles), 22 features, 8 workstreams, phase gates

## Entities

- [entities/personas.md](entities/personas.md) — seven doors: member, clerk, staff, resident, press, newcomer, student
- [entities/town.md](entities/town.md) — MaiCity the town: its cast, streets, and seed data
- [entities/application.md](entities/application.md) — the 20-panel living application, panel by panel

## Meta

- [SCHEMA.md](SCHEMA.md) — how agents maintain this wiki (ingest/query/lint)
- [log.md](log.md) — chronological record since 2026-12-09
