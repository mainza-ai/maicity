# Free forever — no pricing wall, ever

> Foundational rule, elevated to a charter (Dec 2026). MaiCity is open
> source software for public bodies. **A pricing wall on the core
> product would limit its greatness** — the town of 16,000 with no
> credit card gets the whole thing, forever. This document audits every
> layer for hidden meters and states the test every change must pass.

## The rule

1. **The software is free forever.** Apache 2.0, download, run, modify,
   redistribute. No per-seat fees, no usage metering of residents, no
   feature gates, no "Pro town" tier of the *software*.
2. **No required third-party account, credit card, or API key** to run
   the core product fully on one small VPS.
3. **Paid things may exist only *around* the software** (hosting
   convenience, support, training, migration help) — priced so a town
   of 16,000 can afford them, and they buy *convenience*, never
   capability. (plan.md sustainability, now binding everywhere.)
4. **No ads, no trackers-for-profit, resident data is never sold or
   inferred for advertising.** Ever. (SPIRIT.md/HELP.md agree.)
5. **Exit is free too:** full export (JSON/CSV/PDF) at any time, so
   "free" can't become "trapped."

**The PR test:** *"Can a town with only a $5 VPS and no credit card run
this fully, forever?"* If no — it's an optional enhancement with a
documented free fallback, or it doesn't ship.

## Dependency audit — every meter in the stack, and its free path

Researched stacks (STACK.md/MAPS.md/MEMORY.md) audited 2026-12-12:

| Layer | Metered temptation | Free-forever default (the product) | Optional paid enhancement |
|---|---|---|---|
| Maps basemap | Google Dynamic Maps $7/1k loads; 2D Tiles metered | **MapLibre + self-hosted PMTiles town extract: $0, offline** | Google Embed (free/unlimited), Dynamic Maps, photorealistic 3D — budgeted, governed, never required (MAPS.md) |
| Geocoding | Google Geocoding $5/1k | Self-hosted Nominatim (town extract) | Google backstop, cached per its terms |
| 3D tiles | Google Photorealistic $6/1k roots | Own 3D Tiles from OSM buildings/county LiDAR, self-hosted | Google photorealistic where covered + budget-capped |
| Sync | Electric Cloud (hosted) | ElectricSQL self-host (Apache-2.0) on the town box | Electric Cloud convenience hosting |
| Realtime | Cloudflare Durable Objects (usage-billed) | Self-hosted WebSockets on the town box | Durable Objects in hosted mode only, council-chosen residency |
| Database hosting | Neon/Supabase/RDS | Own Postgres + PITR backups on the VPS | Managed Postgres for hosted mode |
| AI models | Hosted LLM APIs per-token | **Mode C: no AI at all (core fully works)**; Mode B: local model on town hardware | Mode A: council's own key — *their* choice and cost, never required, never ours to meter |
| Embeddings/rerank | Hosted vector/embedding APIs | Local embedding model + pgvector in Postgres | Hosted rerankers behind eval gate (MEMORY.md) |
| Object storage | S3 egress fees | MinIO/self-host on the box; S3-compatible | Cloud storage in hosted mode |
| Error tracking | Sentry SaaS seats | OTel + local logs; self-host GlitchTip-class if wanted | Hosted error tracking, hosted mode only |
| Email | Transactional email per-message | In-app notifications primary; council's existing SMTP | Transactional providers, council's choice |
| Auth | Auth0-style MAU pricing | Passkeys/sessions in our own Postgres | Enterprise OIDC *brought by the city* (their IdP, their terms) |
| Docs/prototype/wiki | — | Static files, GitHub, $0 | — |

## What "free" must never become

- **Free to start, pay to matter** — feature tiers, seat limits,
  export-behind-paywall: prohibited shapes, not just bad pricing.
- **Free core, metered soul** — if the *map*, the *memory*, or the
  *help routes* quietly require a paid API, the product has a wall
  with extra steps. Every such integration ships with its free
  fallback *first* (see MAPS.md provider interface).
- **Open-washing** — the license is Apache 2.0 for the whole product;
  any future proprietary component must be an *optional, separable*
  enhancement, never load-bearing (and would need a charter amendment
  logged in the wiki).

## Funding without walls (the honest sustainability note)

Open source ≠ unfunded (plan.md). Legitimate, wall-free revenue:
hosted convenience (cost + small margin, explicitly never gating
features), onboarding/migration/training for clerks' offices,
support plans, grants and fiscal hosting, voluntary sponsorship with
no roadmap influence. Governance (FOUNDATION.md) moves toward a
neutral host so no town depends on one maintainer's goodwill.

## Connections

- [STACK.md](STACK.md) §0/§9 — every layer audited above originates here
- [MAPS.md](MAPS.md) §§2–5 — the worked cost model this charter constrains
- [MEMORY.md](MEMORY.md) §5 — memory privacy/deletion as part of "free to leave"
- [SPIRIT.md](SPIRIT.md) — belief data never monetized, inferred, or targeted

## Sources

Repo audit 2026-12-12 (`grep -ri pricing|paid|per-seat` across all
docs): existing guarantees in README/FOUNDATION/plan.md §§Sustainability;
upstream pricing from docs/GPU.md, docs/MAPS.md, docs/STACK.md research.
