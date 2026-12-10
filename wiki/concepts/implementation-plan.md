# Implementation plan — bringing MaiCity to life, open to everybody

**Canonical plan: `docs/IMPLEMENTATION.md`.** This page is its wiki summary.

## The access doctrine (the heart of it)

**At face value, anybody can access the entire application. Profiles
and creation are opt-in.** No secret society, no login wall:

- **Visitor (no account/name/email):** reads everything public,
  walks the map, watches the story, gets help, sits in the Quiet Room
- **Guest contributor:** pseudonym + on-device key to post needs/claims
- **Verified resident:** privacy-respecting attestation (clerk/library
  code — never a government-ID upload) to host assets
- **Civic roles:** clerk-provisioned keys for record actions only

The only gates are *safety* gates (minors, pastoral care, record
integrity) — protection, never secrecy. Every surface carries a
barrier audit (account? cost? device? language? connectivity?) and a
PR adding a wall needs a waiver.

## Plan shape

22 features (F1–F22) · 8 workstreams (core, ledger/sync, ingestion+
wedge, capture, community build, AI engine, frontier visuals, ops/
care) · phases: 1 wedge (Gate 1 blind backtest) → 2 pilot (Gate 2:
clerk saves time) → 3 clerk's week → 4 asked-for only. Global gates:
town eval green, WCAG 2.2 AA, mobile/GPU budgets, restore drill,
safeguarding current. Definition of done: a resident with a mid-range
phone and no account can read the briefed packet, find the meeting,
get help, offer an hour, and sit quietly — while the clerk stamps it
all into a fifty-year record.

## Connections

- [../roadmap.md](../roadmap.md) — phases condensed, gates, open decisions
- [free-forever.md](free-forever.md) — the no-pricing-wall charter this extends
- [mobile-first.md](mobile-first.md) — the reference device every phase is tested on

## Sources

`docs/IMPLEMENTATION.md` (canonical), `plan.md` (90-day plan + gates).
