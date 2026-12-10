# Roadmap — phases, gates, spikes, open decisions

Canonical plan lives in `../plan.md`; this page is its living summary.
Gates are kill/pivot criteria, not decoration. The comprehensive
build plan — access tiers, per-surface barrier audit, workstreams
A–H, safety/legal gates, staffing — is
[`docs/IMPLEMENTATION.md`](../docs/IMPLEMENTATION.md); summary at
[concepts/implementation-plan.md](concepts/implementation-plan.md).

## Phases

- **Phase 0 — foundation (done, Dec 2026):** repo, license, docs,
  CI, Wiki (this), application, research briefs (GPU/stack/memory/help/
  spirit). ↩ `wiki/log.md`
- **Phase 1 — wedge + core:** upload UI, cited Packet Copilot on real
  public packets, MaiCity, core model, export · clerk/member
  interviews · **town eval set built first** (memory-systems gate).
  *Spikes:* PixiJS 3-machine frame table · Electric-vs-PowerSync
  offline-write test · shell bundle check on low-end Android.
  - **Gate 1 (blind backtest):** ≥4 of 5 members prefer briefing to
    raw packet; clerk spot-check finds no material factual errors.
- **Phase 2 — capture, memory, care:** Live Meeting Mode (gavel stamp),
  Motion Tracker, Decision Memory backfilled, public portal/vote
  tracker, verified help directory, first live pilot meeting;
  Graphiti-style temporal projection; personal-memory opt-in spike.
  - **Gate 2:** clerk says the system *saves* time; ≥1 real motion
    tracked vote→done; ≥1 decision recalled that would've re-litigated.
- **Phase 3 — the clerk's week:** Packet Builder, Minutes Drafter,
  Staff Report Templates, Question Queue, Public Comment Manager.
- **Phase 4 — the rest, only when a pilot asks by name:** Constituent
  Inbox, Budget Simulator, Ordinance Workbench, Parcel Lens,
  decision nebulae, taught quiet-room spaces (post SPIRIT gates).

## Open decisions (`` — lint turns these into research)

- [ ] **Trademark/domain check** for the MaiCity name; test with 3 clerks
- [ ] Shell revisit trigger: Next.js bundle/TTI on low-end Android (→ SvelteKit spike?)
- [ ] Sync engine: ElectricSQL vs PowerSync (Phase-1 spike criteria in STACK §4)
- [ ] First importer: which agenda platform does the pilot city use?
- [ ] Legal reviewer identified (city attorney / League contact) before Phase 2
- [ ] Wiki rewrite pass on plan.md/FOUNDATION.md legacy ledger framing (RELATIONSHIPS supersedes — full rewrite approved as follow-up)
- [ ] Pilot city outreach: clerk-first, Plan B second city if no reply in 2 weeks (archetype only — no named city in docs)

## Connections

- [overview.md](overview.md) · [log.md](log.md) — what already shipped
- [concepts/trust-and-citation.md](concepts/trust-and-citation.md) — gate philosophy

## Sources

`plan.md` (90-day plan, gates, kill criteria), `docs/STACK.md` §9, `docs/MEMORY.md` §6, `docs/SPIRIT.md` §5.
