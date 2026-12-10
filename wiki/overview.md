# Overview — MaiCity in one page

**MaiCity is the memory and follow-through layer for city councils** —
free, open-source (Apache 2.0), one town per deployment, built for a
small pilot city archetype (about 16,000 people, part-time council
with day jobs, a clerk's office that does everything, no IT department)
and designed for any council on earth.

## The north star (in priority order)

1. **People first** — relationships, flow, and serendipity over
   schemas and hierarchies; data as traces of who was affected and who
   helped; governance as neighbors taking turns hosting; a village
   philosophy of hospitality — helping strangers and neighbors alike,
   welcoming newcomers as family arriving.
   → [concepts/relationships-first.md](concepts/relationships-first.md),
   [concepts/village-hospitality.md](concepts/village-hospitality.md)
2. **One shared town memory** — every module reads/writes the same
   record, with validity windows; answers cite their sources or stay
   silent. → [concepts/trust-and-citation.md](concepts/trust-and-citation.md),
   [concepts/memory-systems.md](concepts/memory-systems.md)
3. **A civic social network, not a feed** — the graph is made of
   motions, places, and questions (not followers); every role gets a
   unique home over the one Ledger.
   → [concepts/social-graph.md](concepts/social-graph.md),
   [entities/personas.md](entities/personas.md)
4. **Frontier visuals, human sense-making** — generative, GPU-intensive,
   out-of-this-world surfaces where every element resolves to a real
   person, place, or promise. → [concepts/frontier-visualization.md](concepts/frontier-visualization.md),
   [concepts/gpu-rendering.md](concepts/gpu-rendering.md)
5. **Care is infrastructure** — emergency/mental-health/legal/police/
   everyday help in ≤3 taps, a protected layer for children, and a
   carefully-gated safe space for spirituality.
   → [concepts/help-and-care.md](concepts/help-and-care.md),
   [concepts/spiritual-safety.md](concepts/spiritual-safety.md)

## Status

Phase 0 — foundation, production-directed. Repo, governance docs,
research briefs, wiki, and the working front-end application in
`app/` exist; backend services land in Phase 1. The wedge (plan.md): *drop in a council packet PDF, get a cited
briefing in minutes* — then gated phases with kill criteria.
→ [roadmap.md](roadmap.md)

## Stack in one line

Next.js PWA shell · PixiJS/WebGPU GPU tiers (WebGL2, calm DOM twins) ·
Postgres + ElectricSQL local-first sync · FastAPI monolith · Docling
ingestion · Docker Compose on a $5–10 VPS.
→ [concepts/gpu-rendering.md](concepts/gpu-rendering.md),
[concepts/memory-systems.md](concepts/memory-systems.md), raw: `docs/STACK.md`

## Connections

- [index.md](index.md) — everything, catalogued
- [entities/application.md](entities/application.md) — what exists today, clickable
- [entities/town.md](entities/town.md) — the town itself: cast, streets, seed data
- [sources.md](sources.md) — raw sources this wiki compiles
