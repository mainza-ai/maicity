# Implementation plan — bringing MaiCity to life, open to everybody

> The build plan for the whole application, synthesizing every brief in
> `docs/` and the wiki. Companion docs are cited per section; where they
> conflict, that doc + `wiki/SCHEMA.md` govern. Status: front-end
> application live in `app/`; this plan schedules everything behind it.

## 1. First principles (non-negotiable, in order)

1. **Open by default — barrier to entry is a design bug.** At face
   value, *anybody* can access the entire application: read the public
   record, walk the map, watch the week, get help, sit in the Quiet
   Room. **Profiles and creation are opt-in.** We are not forcing
   people into a secret society; this is an open community platform.
2. **Free forever** (docs/FREE.md): no pricing wall on the software,
   no required paid API, no account with a third party.
3. **People first** (RELATIONSHIPS.md): relationships, hospitality,
   serendipity; data is traces of who was affected and who helped.
4. **Trust rules** (plan.md): cite-or-silence, brief-don't-decide,
   humans own the record, show gaps, measure in public.
5. **Mobile-first** (MOBILE.md): phone portrait is canonical;
   low-end Android + metered data is the reference reality.
6. **Frontier visuals, human sense** (FRONTIER.md/GPU.md): GPU tiers
   with calm DOM twins; generated elements resolve to real people,
   places, promises.
7. **Safety gates are launch gates**: help/child/spiritual layers ship
   only behind their safeguarding+legal reviews (HELP.md/SPIRIT.md) —
   safety exceptions are about *protection*, never secrecy.

## 2. Access tiers — who needs what (the barrier audit)

### 2.1 Tiers

| Tier | How you get it | Can do |
|---|---|---|
| **Visitor** (no account, no name, no email) | Open the app | Read everything public: portal, packets/briefings, votes, map, constellation, Town Story, decision memory, help directory (tap-to-call), Quiet Room (anonymous candle), AI-engine *settings themselves*, living-sim rehearsal |
| **Guest contributor** (pseudonym + device key, still no email/ID) | One-tap on-device key, self-chosen display name | Post a need, offer a skill, claim a request (queued locally, syncs when connected); actions visible under chosen name |
| **Verified resident** | Residency attestation that respects privacy: clerk/library-issued code, utility-address match, or in-person host confirmation — *never* a government-ID upload requirement | Host assets, claim verified requests, build capacity, passport persistence across devices |
| **Civic roles** (member/clerk/staff/attorney) | Provisioned by the clerk in person | Live capture, packet building, minutes sign-off, directory publishing |
| **Press** (optional badge) | Masthead/domain or editor vouch | Verification-desk extras; no content advantage |

**The only gated spaces** are safety-gated, never secrecy-gated:
minor-facing spaces (hosted/visible only), pastoral counseling
(redirected to real communities, HELP/SPIRIT), and role actions that
write the official record (clerk/member keys — accountability, not exclusivity).

### 2.2 Per-surface barrier audit

| Surface | Account? | Cost? | Device/connectivity | Language/literacy | Mitigation built into plan |
|---|---|---|---|---|---|
| Public portal/read | **None** | $0 | Works offline (town pack), low-end Android | Plain language, i18n, read-aloud | Visitor tier; PMTiles offline |
| Packet briefings | **None to read** | $0 (Mode C/B) or council's key (Mode A) | Queue offline, deliver when connected | Citations are tappable, not jargon | Eval-gated accuracy |
| Help routes | **None** | $0 (911/988/211/Childhelp are free lines) | Tel: links work on any phone; print fridge card | Kid mode, icons+words, multilingual | §6E directory verification |
| Map/Parcel Lens | **None to view** | $0 own tiles | Offline PMTiles; 3D only flagship | Search by address/street name | Own-data-first (MAPS.md) |
| Build/contribute | Guest key (no email) | $0 | Local queue → sync | Hosts help in person; phone-first forms | §6E flows |
| Quiet Room | **None** (anonymous candle) | $0 | Text-light by design | Plural opt-in chips, nothing stored | Safety gates §7 |
| AI engine settings | None to *open*; key is *yours* | Your choice incl. $0 local/none | Local mode works offline | Egress stated in plain words | LLM.md §2/§4 |
| Live meeting view | **None (public)** | $0 | Low-data text mode tier | Big type, captions | Meeting Mode + calm tier |
| Official record actions | Role key (clerk/member) | $0 | Capture works offline | Guided, trained in person | Shadow-mode pilot (§8) |

**Acceptance rule:** any PR adding a login wall, a paid dependency, or
a desktop-only flow needs a barrier waiver in the PR + wiki log entry.
Default answer is no.

## 3. Feature inventory (everything, mapped)

| # | Surface | Phase | Source doc |
|---|---|---|---|
| F1 | Public portal + Vote Tracker (permanent URLs, export) | 2 | plan Pain 9 |
| F2 | Packet Copilot (cited briefings, honesty gaps) — **the wedge** | 1 | plan Pain 1/11 |
| F3 | Ingestion pipeline (Docling, OCR, provenance, importers) | 1 | plan Architecture |
| F4 | Live Meeting Mode + Minutes Drafter (human sign-off) | 2–3 | plan Pain 12 |
| F5 | Decision Memory (temporal facts, time-machine search) | 2 | plan Pain 2 |
| F6 | Motion Tracker / mission board | 2 | plan Pain 3 |
| F7 | Agenda & Packet Builder + notice deadlines | 3 | plan Pain 12 |
| F8 | Staff Report Templates + Question Queue | 3 | plan Pains 7/11 |
| F9 | Public Comment Manager (grouped duplicates, river) | 3 | plan Pain 7 |
| F10 | Constituent Inbox (routed, answered publicly, classified) | 4* | plan Pain 4 |
| F11 | Budget Simulator (seesaw, scenarios attach to motions) | 4* | plan Pain 5 |
| F12 | Ordinance Workbench (drafts, attorney-reviewed) | 4* | plan Pain 6 |
| F13 | Parcel Lens (zoning/permits/history on real parcels) | 4* | plan Pain 8 |
| F14 | Build/commons (assets, requests, skills, capacity map) | 2–3 | BUILD.md |
| F15 | Help directory + care routing (+ kid layer) | 2 | HELP.md |
| F16 | Quiet Room + shared-table events | gated | SPIRIT.md |
| F17 | Living sim + Town Story + Passport (rehearsal/mirror) | 1–2 | LIVING.md, STORYTELLING.md |
| F18 | Constellation + particle sky + Meeting Mode (GPU tiers) | 1–2 | FRONTIER.md, GPU.md |
| F19 | AI Engine settings (plug-in LLM, eval-gated) | 1 | LLM.md |
| F20 | Taste onboarding + personal memory (opt-in, on-device first) | 2 | MEMORY.md, Lacuna GenUI |
| F21 | Town map (MapLibre+PMTiles+PostGIS; Google optional) | 2 | MAPS.md |
| F22 | Wiki itself as living docs (this repo pattern) | 0 ✓ | wiki/SCHEMA.md |

\* Phase-4 items ship only when a pilot city asks by name (plan.md rule).

## 4. Target architecture (contracts, not just products)

```
Clients: PWA shell (Next.js, mobile-first) ── DOM semantics always
  ├─ GPU surfaces (PixiJS tiers: WebGPU → WebGL2 → Calm; Rive micro-motion)
  └─ Local-first store (ElectricSQL Shapes / PowerSync spike outcome)
Core service (FastAPI modular monolith, town box):
  ├─ Ledger API (temporal facts, audit chain, roles, classification)
  ├─ Ingestion workers (Docling → chunks → FTS+pgvector, provenance)
  ├─ AI engine adapter (OpenAI-compatible; capability probe; eval gate;
  │    redaction; streaming; tool-calling to Ledger; vault-held keys)
  ├─ Realtime (self-hosted WebSockets: live meeting, presence)
  └─ Jobs (briefings, reflection batches, retention, backup verification)
Data: Postgres (+PostGIS, +pgvector) canonical · PMTiles extracts ·
      object storage (MinIO) for originals · git for procedural memory
Ops: Docker Compose + Caddy · PgBouncer · WAL PITR · OTel ·
     CI: tests + wiki lint + eval subset + a11y/gpu-tier checks
```
Detail per layer: STACK.md. Narrow contracts that must not break:
Ledger temporal-fact schema · citation pointer (doc, page, span) ·
engine adapter interface · map provider interface · sync shapes.

## 5. Data model sketch (core entities)

Council, Member, Term · Meeting, AgendaItem, Packet, Document
(original + extracted text + page spans) · Motion, Vote, Ordinance ·
ActionItem/Mission (owner, deadline, status) · TemporalFact
(subject, predicate, valid_from/to, superseded_by, episode/citation) ·
Asset, Request, SkillOffer, Claim (BUILD.md verbs) · HelpEntry
(verified directory, checked_at, maintainer) · Place/Parcel/Zone
(PostGIS) · MemoryPersonal (opt-in silo, TTL, consent record) ·
EngineSettings (vault ref, capability profile, eval score) · AuditEntry
(hash-chained). One town per database — multi-town means many
deployments, never one shared resident database.

## 6. Workstreams (parallelizable, with acceptance)

**A. Core platform** — PWA shell mobile-first, design tokens Day/Night,
i18n framework, a11y (WCAG 2.2 AA), auth tiers (§2), Visitor experience
pixel-complete. *Accept:* full public read journey with **no account**
on a 360px low-end emulator + TalkBack pass.
**B. Ledger & sync** — Postgres schema incl. temporal facts/PostGIS,
ElectricSQL shapes, PgBouncer, PITR + restore drill, retention jobs.
*Accept:* restore drill timed; shapes sync offline→online conflict-free.
**C. Ingestion + wedge** — Docling pipeline, FTS+pgvector hybrid,
Packet Copilot with citations/honesty box, **town eval set v1**
(15–20 packets, temporal+adversarial questions). *Accept:* Gate 1.
**D. Capture & follow-through** — Live Meeting Mode, Minutes Drafter,
Mission Tracker, public portal/vote tracker. *Accept:* Gate 2 metrics.
**E. Community build** — PMTiles pipeline + PostGIS parcels, assets/
requests/skills flows, help directory (partner-verified), Quiet Room
behind §7 gates. *Accept:* a real request claimed→confirmed→mapped.
**F. AI engine** — server adapter, capability probe, vault, redaction,
streaming briefings, tool-calling, eval-gated switching UI (extends
the built settings panel). *Accept:* swap models in settings; eval
regression blocks promotion; Mode C still fully works.
**G. Frontier visuals** — Pixi spike (3-machine frame table), compute
constellation, Town Story director+judge, governor tiers.
*Accept:* frame budgets (§9) on reference devices; DOM twins verified.
**H. Ops, quality, care training** — Compose hardening, backups,
observability, CI (tests/eval/a11y/lint), host/greeter training +
safeguarding (HELP §6), accessibility audits, docs/wiki upkeep.

## 7. Safety, privacy & legal workstream (runs from day one)

Data classification per jurisdiction (lawyer-reviewed in pilot);
belief/health/minor data: never collected by default, never inferred,
deletion verified by test; minors: no accounts <13 without guardian
consent, no adult↔minor private channels, vetted paired hosts;
spiritual spaces: SPIRIT.md gates (advisory circle, neutrality review)
before launch; open-meeting design (no member↔member channels);
retention schedules + legal hold; incident response + transparency
log (aggregate, privacy-safe). *Accept:* written review sign-offs
filed in wiki before the features they gate.

## 8. Phased timeline (90-day core from plan.md, extended to launch)

| Phase | Weeks | Milestones | Exit gate |
|---|---|---|---|
| 0 Foundation | done | Repo/wiki/application/research (this plan) | CI+lint green baseline |
| 1 Wedge | 1–6 | Eval set v1; ingestion→briefing spike on 15–20 packets; upload UI; Compose stack (Postgres/Electric); settings server-side; **spikes:** Pixi tiers, sync engine | **Gate 1:** blind backtest ≥4/5 members prefer briefing; clerk spot-check zero material errors; legal review of meeting/records design |
| 2 Pilot | 7–12 | Shadow-mode live meeting; Live Capture; Mission Tracker; Decision Memory backfill (2–5 yrs); portal; help directory v1; build-map v1 (assets/requests) | **Gate 2:** clerk saves time; ≥1 motion vote→done; ≥1 recalled decision; resident median response baseline → target set |
| 3 Clerk's week | 13–26 | Packet Builder, Minutes Drafter, Staff Templates, Question Queue, Comment Manager; Town Story director; personal memory opt-in | Clerk-week hours measurably down; Gate-2 metrics hold at scale |
| 4 Asked-for | 26+ | Inbox, Budget Simulator, Ordinance Workbench, Parcel Lens depth, Quiet Room (post-gates), 3D flyovers (post-coverage/budget) | Each item: named pilot request + its own eval/safety gate |

Staffing assumption: 1–2 engineers + clerk-advisory time (~2h/wk) +
design review. Estimates are order-of-magnitude for planning, re-based
after the Phase-1 spike measurements (frame tables, ingestion
throughput, eval scores) — the plan is a living wiki page, updated at
every gate (SCHEMA.md operations).

## 9. Quality gates (global, every phase)

- **Eval:** town eval set green (citation accuracy, temporal
  correctness, superseded-fact leakage = 0 critical) before any model/
  prompt/pipeline change ships (MEMORY.md §4 budgets).
- **Access:** Visitor journey account-free; WCAG 2.2 AA checks;
  320px + 200% zoom + reduced-motion/data passes.
- **Performance:** mobile budgets (MOBILE.md §3) + GPU frame budgets
  (GPU.md governor) on reference hardware.
- **Ops:** backup restore drill passes; no required paid service in
  the default Compose profile (FREE.md PR test).
- **Care:** safeguarding training current for every host facing
  minors/vulnerable people; incident log reviewed monthly.

## 10. Pilot & launch playbook (summary; canonical in plan.md)

Clerk first, then manager, then members · backtest on past packets
before any process change · shadow mode for the first real meeting ·
one-page pilot agreement (data stays where, either side can stop) ·
city attorney review early · publish honest numbers + case study with
permission. Baselines captured *before* pilot (prep time, minutes
lag, motion ownership %, response times — plan.md metrics table).

## 11. Team, contributors, governance

BDFL → maintainer ladder (FOUNDATION.md) with the RELATIONSHIPS.md
amendment: hosting circles for community care roles, decisions in
public, wiki as institutional memory. Good-first-issues mapped per
workstream A–H (docs, translations, one importer, one parcel layer,
eval questions). Fiscal-host path when outside maintainers/pilot
funding arrive; sustainability only via FREE.md-clean channels.

## 12. Risks & mitigations (top six)

1. **Ingestion quality** (scans/tables) → provenance, honesty gaps,
   eval-gated; budget real time (plan.md).
2. **Clerk rejects added work** → shadow mode, Gate 2 is hers to judge.
3. **Scope sprawl** → wedge-first, Phase-4-by-request, kill criteria.
4. **Legal missteps** (meetings/records/belief-data) → §7 gates before features.
5. **Meter creep** (maps/models/hosting) → FREE.md audit + provider interfaces.
6. **Benchmark/model drift** → our eval set is the arbiter; switching is gated (LLM.md).

## 13. Definition of done (the whole application)

A resident with a mid-range phone and no account can, in one sitting:
read tonight's packet briefed with citations · see how their member
voted in 30 seconds · find tonight's meeting on the map · ask for
help and reach a human · post a need or offer one hour · sit in the
Quiet Room anonymously · and watch the town they helped build glow —
while a clerk, with one tap, stamps the vote into a record the whole
town can trust for the next fifty years. *That's* when it's brought
to life.

## 14. Audit revisions (2026-12-12, from docs/REPORT.md)

An executed audit (headless render + static inventory + test runs)
found the front end sound (0 console errors, all anchors/refs valid)
with seven P0 gaps — all *unbuilt*, none *broken*. This round closed
the cheap ones and re-sequences the rest:

**Done from the report:** device persistence for stamps/candles/board/
build/sim state · PWA manifest + offline service worker · global
search (17 destinations, `/` shortcut) · backend scaffold v0
(`services/api`: health, LLM settings without key storage, guarded
server-side probe; Compose api+Postgres; 4/4 tests) · smoke harness
in CI.

**Revised sequencing (supersedes §8 ordering where they differ):**
1. **Eval harness + ingestion spike first** — the wedge's critical
   path; nothing downstream is safe to scale until citation accuracy
   on real packets is measured.
2. **Ledger schema + ElectricSQL spike** in parallel (temporal facts,
   PostGIS, audit chain) — replaces the in-memory settings store.
3. **Identity tiers just before pilot** — visitor-first means the
   pilot can run guest-tier while verified-resident attestation is
   built with the clerk (not before; not after).
4. **Map spike** (PMTiles extract + one county parcel layer) when
   Parcel Lens becomes the asked-for moment; GPU compute constellation
   after the Pixi frame-table spike, per GPU.md governor rules.
5. **Kill criteria unchanged:** Gate 1 (blind backtest) and Gate 2
   (clerk saves time) still kill/pivot phases regardless of schedule.

Full evidence and metrics: docs/REPORT.md.
