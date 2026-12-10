# MaiCity Foundation

Name decided by repo creation: MaiCity. Repo: github.com/mainza-ai/maicity. Status: foundation — front-end application live in `app/`; backend services Phase 1. (Earlier drafts used the working name "OpenGavel"; plan.md decision 1 was settled in favor of MaiCity when this repo was created.)

## Mission

Every city council on earth should be able to run better meetings for free. MaiCity is open source software that helps city councils prepare, decide, remember, and follow through. Any council can download it, run it on its own server, and shape it. No vendor lock-in, no per-seat fees, no data held hostage.

## Why open source, why now

- Councils are public bodies. Their tools should be public too.
- Small cities cannot afford enterprise civic software. The tool must run on a five dollar VPS.
- The same problems repeat in every council chamber on the planet: giant packets, lost memory, motions that vanish after the vote. Solve once, share everywhere.
- The first deployment is a small pilot city (about 16,000 people, part-time council, one clerk’s office), not the only one. Build for that town, design for everywhere.

## License: Apache 2.0 (recommended)

- Permissive, with a patent grant, friendly to governments, vendors, and volunteers.
- Matches Kubona, so Mainza's projects stay consistent.
- Alternative: AGPL-3.0 would force anyone hosting a modified version to share their changes. Stronger sharing, weaker adoption. If forcing improvements back matters more than maximum adoption, switch to AGPL before the first public commit. Decision needed from Mainza.

## Principles (the foundation contract)

1. One city, one deployment. Each council runs its own instance and owns its own data. No central server.
2. Public by default, private by design. Council business is public record. Constituent personal data stays private, with clear boundaries and no cross-city sharing.
3. No lock-in, no pricing wall. The software is free forever — no per-seat fees, no feature gates, no required paid APIs. Full export at any time: JSON plus PDF. Standard formats only. (Charter + dependency audit: docs/FREE.md.)
4. Cheap to run. Docker Compose, one command, runs on a five dollar VPS. No exotic dependencies.
5. AI is optional. The Packet Copilot works with any model, including local models. No council data leaves the instance unless that council chooses a hosted model.
6. Accessible from day one. WCAG 2.2 AA. Keyboard navigable, screen reader friendly.
7. Built for translation. English first, but every string goes through i18n. Any council on the planet means any language.
8. Boring technology, exciting product. Proven stack, small surface area, easy for a volunteer to run and fix.
9. Modules, not a monolith. Core plus independent modules. A council adopts what it needs.
10. Honest about limits. The tool briefs and tracks. It does not decide. Council members decide.

## Stack (proposed — researched and updated in docs/STACK.md, Dec 2026)

See [docs/STACK.md](docs/STACK.md) for the deep-research version: Next.js shell, PixiJS/WebGPU GPU tiers, Postgres + ElectricSQL local-first sync, FastAPI monolith, Docling ingestion — with spike criteria and revisit triggers for every layer.

- Frontend: Next.js, React, TypeScript. Matches Mainza's React experience and Kubona's console.
- Backend: FastAPI, Python. The most common language among civic tech volunteers, and AI work is Python native.
- Database: PostgreSQL.
- Search: Postgres full text to start. No separate search engine until volume demands it.
- Deploy: Docker Compose, one command. Single binary ambitions later, not now.
- Auth: email plus password to start, with SSO hooks (OIDC) for cities that have it.
- CI: GitHub Actions. Tests, lint, typecheck, build on every PR.

## Repo layout (proposed)

```
maicity/
  apps/web/                  Next.js frontend
  apps/api/                  FastAPI backend
  packages/shared/           Shared types, i18n strings
  modules/packet-copilot/    First module
  modules/decision-memory/   Planned
  modules/motion-tracker/    Planned
  docs/                      Architecture, deployment, governance
  docker-compose.yml
  README.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md, LICENSE
```

## Core data model (first sketch)

- Council, Member, Term, Meeting, AgendaItem, Packet, Document, Vote, Motion, Ordinance, Minutes, ConstituentMessage, ActionItem.
- One deployment holds one council. Multi-city means many deployments, not one database.
- Every public document keeps its original file plus extracted text plus a permanent URL.

## Governance (to start)

- BDFL: Mainza, as founder. Decisions in public: issues and discussions, not DMs.
- Maintainer ladder: contributor, reviewer, maintainer. Earned by doing the work.
- Public roadmap in the repo. Good first issues labeled. No drive-by PRs without tests.
- Code of Conduct and Security policy before the first public commit.
- The pilot partner is a small city like the one above. The first deployment is a real council, not a demo.

## Practice-town seed data

- Fictional "Demo City" seed data: a council, members, meetings, packets, votes. Anyone can run the demo in minutes and see the whole product before touching a real packet.

## Roadmap

- Phase 0, foundation (now): repo, license, docs, CI, Docker Compose skeleton, practice-town seed data. This document.
- Phase 1, core plus Packet Copilot: meetings, agendas, packets, members, and the packet briefing. First real value.
- Phase 2, memory and follow-through: Decision Memory, Motion Tracker.
- Phase 3, the rest: Constituent Inbox, Budget Simulator, Ordinance Workbench, Public Comment Manager, Parcel Lens, Staff Question Queue, Vote Tracker.

## Prior art (adjacent, not competition)

- Councilmatic (DataMade, open source): tracks council legislation and votes. MaiCity differs by focusing on meeting prep, institutional memory, and follow-through, and should interoperate rather than duplicate.
- Granicus, CivicPlus: proprietary, expensive. The reason this exists.

## Open decisions for Mainza

1. Name: **decided — MaiCity** (this repo). Still open: trademark/domain check and testing with three clerks, per plan.md decision 1. The abandoned working name OpenGavel collided with Sinforge/OpenGavel (a blockchain auction platform, different space).
2. License: **decided — Apache 2.0** (see LICENSE).
3. Repo home: **decided for now — mainza-ai/maicity**; revisit a neutral org/fiscal host once there are outside maintainers (plan.md decision 3).
4. First pilot: a small city of about 16,000 (part-time council, clerk-led office) — approach the clerk first, via the clerk’s professional network if no direct introduction lands.
