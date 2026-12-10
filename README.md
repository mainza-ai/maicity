<p align="center"><img src="assets/milimo_logo.png" alt="MaiCity logo — a stylized lowercase m in white and cyan on black" width="120"></p>

# MaiCity

Open source software that helps city councils prepare, decide, remember, and follow through.

Every council on earth should be able to run better meetings for free. MaiCity is built for a small pilot city first — about 16,000 people, a part-time council, a clerk’s office that does everything — and designed for any council on the planet: download it, run it on your own server, shape it with your community. No vendor lock-in, no per-seat fees, no data held hostage.

**One line:** MaiCity is the memory and follow-through layer for city councils, free to run and owned by the town.

> **Status: Phase 0 — foundation, production-directed.** This is a real
> application being built for real use, not a throwaway trial: the
> front-end application in [`app/`](app/index.html) runs live in your
> browser today, and backend services (API, database, sync) land in
> Phase 1 per [docs/STACK.md](docs/STACK.md). The planned full quick
> start (`docker compose up` → http://localhost:3000) arrives with
> Phase 1. See [FOUNDATION.md](FOUNDATION.md) and [plan.md](plan.md)
> for the stack, build order, and stage gates.

## What it does (planned)

- **Packet Copilot:** reads the whole council packet and briefs each member on what each item decides, what it costs, and what to ask. Every claim cites the exact page and passage; it never recommends a vote.
- **Decision Memory:** searchable institutional memory. Every vote, motion, and ordinance, with the reasoning attached.
- **Motion Tracker:** every motion passed gets an owner, a deadline, and a status. Voting is not the end of the work.

More modules are planned. See FOUNDATION.md for the full roadmap, and
plan.md for the Council Ledger spine, trust rules for the AI, legal
guardrails, and the 90-day gated build order.

## The application

How should this *feel* for a member, a clerk, a resident, and a reporter?
See [docs/EXPERIENCE.md](docs/EXPERIENCE.md) — and open the working
application at [`app/index.html`](app/index.html)
(open it in a browser; no server needed): five doors in, one council week,
a gavel stamp that writes to the same shared town record everywhere.

For the social layer — a civic social network where the graph is made of
motions, places, and questions (not followers), every role gets a unique
home, norms are designed rather than hoped for, and a Civic Passport
rewards doing the loop — see [docs/SOCIAL.md](docs/SOCIAL.md).

And the north star above all of it — people first: relationships, flow,
and serendipity over schemas and hierarchies, data as traces of who was
affected and who helped, governance as neighbors taking turns hosting,
and a village philosophy of hospitality — helping strangers and
neighbors alike, welcoming newcomers as family arriving — see
[docs/RELATIONSHIPS.md](docs/RELATIONSHIPS.md).

Help must be close by, too: emergency, mental-health, police
(non-emergency), legal-aid, and everyday-care routing — with a
protected kid layer for children who need a trusted grown-up — see
[docs/HELP.md](docs/HELP.md).

And it should be beautiful enough to brag about: a drawn town at civic
dawn, Daylight and dark Meeting Mode from one token system, motion that
means something — the standard is in [docs/VISUAL.md](docs/VISUAL.md).
And beyond "visually stunning" altogether: frontier, generative,
out-of-this-world visualization that still resolves to a neighbor, a
place, and a story — aurora colorfields and a Living Constellation of
the town in the application, thinking in [docs/FRONTIER.md](docs/FRONTIER.md)
— including a continuity-anchored Town Story player, from the latest
visual-storytelling research in [docs/STORYTELLING.md](docs/STORYTELLING.md).
And underneath it all, GPU-first rendering — not a regular web app:
WebGPU compute and render bundles at the flagship tier, WebGL2 and calm
tiers beneath, semantics always in the DOM. Research and stack plan in
[docs/GPU.md](docs/GPU.md); the application's particle sky runs
24,000 shader particles live, with your GPU's own FPS readout.
The full stack decision — shell, GPU engines, local-first sync,
backend, ingestion, infra, with scored tradeoffs and spike criteria —
is in [docs/STACK.md](docs/STACK.md). The **AI engine is pluggable** — any OpenAI-compatible LLM (local or hosted, your key) or no AI at all, chosen in the app's ⚙️ AI Engine settings with a live connection test and eval-gated model switching; design in [docs/LLM.md](docs/LLM.md). Memory gets the same treatment:
three strictly separated memories (civic-temporal, personal-opt-in,
procedural), PgBouncer/`pg_stat_statements` database operations,
pgvector-now/vector-DB-later on measured evidence, and our own town
eval set as arbiter over disputed vendor benchmarks — see
[docs/MEMORY.md](docs/MEMORY.md). And nothing is static: a living
simulation layer (MaiCity agents with routines, moods, and finite
host energy; seasons; emergent town events) makes the community feel
alive — as a labeled practice-town mirror that never touches the official
record. See [docs/LIVING.md](docs/LIVING.md) and wake the town in the
application. And the point of the mirror is real building: residents add
assets, post needs, offer skills, and show up — expanding the town's
actual Welcome/Care/Knowledge/Commons capacity block by block. See
[docs/BUILD.md](docs/BUILD.md) and the Build panel in the application —
which now sits on a real map of the town (own-data-first cartography:
MapLibre + PMTiles + PostGIS parcels, Google's photorealistic 3D as a
governed enhancement; see [docs/MAPS.md](docs/MAPS.md)).

And spirituality — church, prayer, and the sacred are core to genuine
connection for many neighbors, so the app makes careful room for them:
an opt-in, plural, neutral Quiet Room where belief is never inferred,
stored by default, or targeted, and safeguarding comes first. Deep
research and the gated design are in [docs/SPIRIT.md](docs/SPIRIT.md).

## Wiki — everything, organized

All of the above (and more) is compiled into an LLM-maintained wiki in
[`wiki/`](wiki/index.md) following Karpathy's LLM-wiki pattern: start at
[`wiki/overview.md`](wiki/overview.md), browse the catalog in
[`wiki/index.md`](wiki/index.md), see everything drawn in
[`wiki/diagram.md`](wiki/diagram.md) (Mermaid: system, week loop, data/memory, roadmap), and read [`wiki/SCHEMA.md`](wiki/SCHEMA.md)
to see how agents keep it current (ingest / query / lint, with
`scripts/wiki_lint.py` running in CI). New contributors and agents:
start there. The comprehensive build plan — access tiers (visitor-first,
opt-in profiles), all 22 features, workstreams, phase gates — is
[docs/IMPLEMENTATION.md](docs/IMPLEMENTATION.md). Executed gap audits
and build evidence are in [docs/REPORT.md](docs/REPORT.md). Playing
over reading is the doctrine in [docs/PLAY.md](docs/PLAY.md) — the
Week Quest game leads the application.
Location-aware by design: enter a ZIP code and MaiCity responds with
your town instance, timezone, county help, and parcel coverage —
precision-labeled, device-only by default. See
[docs/LOCATION.md](docs/LOCATION.md), fed by public local-data
feeds with provenance — Census, weather/alerts, disasters, transit,
parcels — in [docs/LOCALDATA.md](docs/LOCALDATA.md).

## Principles

- One city, one deployment. Each council owns its own instance and its own data.
- Public by default, private by design.
- No lock-in. Full export at any time.
- **Free forever, no pricing wall.** The whole software is Apache-2.0 and runs core-complete with no account, no credit card, and no paid APIs required — every metered service (maps, hosting, models) is an optional enhancement with a documented free self-hosted path. See [docs/FREE.md](docs/FREE.md).
- Cheap to run. One command, five dollar VPS.
- **Mobile-first.** Most residents' primary computer is a phone — phone portrait is the canonical layout (bottom thumb-nav, 44px targets, offline town pack), larger screens expand it. See [docs/MOBILE.md](docs/MOBILE.md).
- AI is optional and local-first capable. No council data leaves the instance unless that council chooses a hosted model.
- Accessible (WCAG 2.2 AA) and built for translation from day one.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Good first issues are labeled. PRs
need tests.

## Conduct & security

- Be kind by default: see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Report vulnerabilities privately, never as public issues: see
  [SECURITY.md](SECURITY.md).

## License

Apache 2.0. See [LICENSE](LICENSE).
