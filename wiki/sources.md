# Sources — the raw layer this wiki compiles

The wiki never modifies sources silently: corrections land in the
source, then the wiki pages citing it are updated + logged.

## Repo raw sources (canonical, in-tree)

| Source | What it is | Wiki pages fed |
|---|---|---|
| `plan.md` | The 410-line master plan: thesis, personas, Ledger spine, pains 1–13, trust rules, legal guardrails, gated 90-day build | overview, trust-and-citation, personas, roadmap |
| `FOUNDATION.md` | Mission, principles, proposed stack/layout, governance, Demo City seed data | overview, roadmap |
| `README.md` | Public face + status honesty (Phase 0, production-directed) | overview |
| `docs/RELATIONSHIPS.md` | North star: relationships, data-as-traces, hosts/circles, village §8 | relationships-first, village-hospitality |
| `docs/EXPERIENCE.md` | Experience brainstorm: five doors, signature moments, visual direction | personas, social-graph |
| `docs/SOCIAL.md` | Civic social network: object graph, norms, passport, metrics | social-graph |
| `docs/HELP.md` | Care routing (911/988/211/Childhelp/CyberTipline/legal aid), child safety architecture | help-and-care |
| `docs/SPIRIT.md` | Spirituality research (Pew, ICO/GDPR, SCIE, mental-health lit) + gated design | spiritual-safety |
| `docs/VISUAL.md` | Stunning standard: signatures, tokens, motion budget, brag test | frontier-visualization |
| `docs/FRONTIER.md` | Beyond stunning: generative surfaces + human guardrails | frontier-visualization |
| `docs/GPU.md` | GPU research: WebGPU/compute/bundles, tiers, governor | gpu-rendering |
| `docs/STACK.md` | Stack decisions, matrices, spike criteria, revisit triggers | local-first-data, gpu-rendering, roadmap |
| `docs/MEMORY.md` | Agent memory landscape + DB performance regime + eval gates | memory-systems |
| `app/index.html` | The living application (20 panels) | application entity (all concepts) |
| Git history (14 commits, 2026-12-09) | The build timeline itself | log.md |

## External research (cited inside the briefs above)

- Karpathy, *LLM Wiki* pattern — gist 442a6bf (this wiki's operating model)
- MDN WebGPU API · Chrome large-scene rendering guide
- PixiJS v8 · Flutter Impeller · Rive Renderer
- ElectricSQL docs · PowerSync comparisons · Cloudflare Durable Objects
- Mem0 / Zep-Graphiti / LangMem / Letta + independent memory benches (disputed — see memory-systems)
- Pew Research (online harassment & religion; religious-content avoidance)
- UK ICO special-category guidance · SCIE faith safeguarding
- Docling (document ingestion) · pgvector/Qdrant/LanceDB evals · PgBouncer practice

## Connections

- [SCHEMA.md](SCHEMA.md) — ingest/query/lint operations over these sources
- [index.md](index.md) — catalog of synthesized pages
