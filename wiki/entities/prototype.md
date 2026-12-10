# Prototype — the living concept demo

`prototype/index.html` — one self-contained file (no dependencies,
works offline), mock Demo City data. It is the touchable thesis of the
whole project: every interaction writes to one shared mock Ledger.
Open it in any browser.

## Anatomy (in page order)

1. **Dawn hero + aurora** — SVG town scene, drifting colorfields; **🌙 Meeting Mode** toggle (deep-links with `?night`).
2. **Five Doors** — persona switcher reshaping job/fear/features/stats *and* the social city-home.
3. **Council loop stepper** — Prepare→Meet→Decide→Follow→Report river.
4. **Living Constellation** — canvas star-map (16 nodes, 19 threads, pulses; tap-a-star stories + name-chip twin; Stir/Calm).
5. **GPU Particle Sky** — 24,000 WebGL2 shader particles + live FPS + WebGPU tier probe.
6. **Town Memory over time** — temporal scrubber 2020–2026 + on-device personal-memory consent/forget demo.
   Plus **adaptive taste onboarding** (Lacuna-informed): 3 pairwise style choices → device-only trait
   profile; the night/day choice applies Meeting Mode live; redo/forget anytime.
7. **Packet Copilot** — citation pops + "could not determine" honesty box.
8. **Live Meeting Mode** — gavel-stamp vote → writes Decision Memory + Mission Board.
9. **Decision Memory** — searchable mock ledger (includes the demo vote once cast).
10. **Mission Board** — promises with owners/deadlines; mark-done stamps.
11. **Budget Seesaw** — drag $120k roads↔library, tradeoff text updates.
12. **Public Portal** — 30-second vote answer; Parcel Lens mention.
13. **Civic Passport** — 10 stamps earned by doing (door/citation/vote/memory/budget/mission/ask/hello/welcome/tend).
14. **City Social Graph** — follow-a-promise chips, community board (ask → routed, duplicates merge, Helpful votes).
15. **Serendipity & small hellos** — encounter cards, shuffle, gratitude, "People you've met."
16. **Welcome Table** — welcome Theo / offer a hand / tell your street's story.
17. **Help, close by** — 6-category router, tap-to-call lifelines, **For kids** toggle; sticky 💛 Help button (all screens).
18. **Living Town sim** — tick-based Demo City: 6 agents with mood/energy/social, emergent event feed, host-energy interventions (welcome/office hours/social), town stats (belonging/energy/harmony). Sandbox mirror only.
    Plus **Build the town together**: tappable block grid — choose an asset (welcome/fridge/tools/bench/library/light), place it, or tap glowing requests to resolve them; Welcome/Care/Knowledge/Commons capacities grow from placements. Rehearsal of the real four verbs (add/post/offer/show up).
19. **Town map** — hand-drawn SVG Demo City with 6 tappable pins (library/welcome/riverfront/request/bench/tools); own-data-first cartography rehearsal (MapLibre+PMTiles+PostGIS in the real build).
20. **Quiet Room** — opt-in plural contemplative space: per-visit chips (not saved), breath minute, anonymous candle wall, shared-table events, safety card.

## Verification habit

Each addition was screenshot/dump-dom verified in headless Chrome
(reveal-on-scroll, night theme, canvas, WebGL2 all exercised; defects
found by screenshot were fixed before commit — see git log).

## Connections

- [demo-city.md](demo-city.md) — its world & cast · [personas.md](personas.md) — its doors
- [../concepts/frontier-visualization.md](../concepts/frontier-visualization.md) · [../concepts/gpu-rendering.md](../concepts/gpu-rendering.md)

## Sources

`prototype/index.html` itself; commit history in `wiki/log.md`.
