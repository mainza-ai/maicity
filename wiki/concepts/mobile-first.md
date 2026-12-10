# Mobile-first — the phone is the town square

**Most people don't use laptops as their primary computer.** MaiCity is
framed and targeted mobile-first: phone portrait is the canonical
layout; larger screens expand the same town, never gate it.

## Rules (docs/MOBILE.md)

- **Bottom thumb-nav** on small screens: Home · Doors · Map · Build ·
  Help — the five verbs of town life, always thumb-reachable; the
  floating 💛 Help button yields to it on phones.
- **44px targets, 16px inputs** (no iOS zoom), one column, priority
  order: do before admire.
- **Reference device = low/mid Android + metered data + dead zones:**
  offline PMTiles/local-first, GPU tiers degrade by device (flagship
  gets the sky, mid phones get calm), no hover-only interactions.
- **Safe-area, reduced-motion/data, screen-reader order** = visual order.
- **Budgets as gates:** LCP <2.5s throttled 4G, help ≤2 taps, request
  resolved ≤3 taps — measured on reference hardware, tested at
  320–430px widths + real low-end device before release.

## Built in app/

`@media (max-width:640px)` layer: compact header (badge yields),
2-up doors/steps, reduced canvas/map heights, min-44px targets,
16px inputs, safe-area bottom padding, fixed mobile nav, FAB hidden
in favor of nav. Desktop layout unchanged above the breakpoint.

## Connections

- [gpu-rendering.md](gpu-rendering.md) — tiers are how spectacle survives phone GPUs
- [help-and-care.md](help-and-care.md) — ≤3 taps to help is a mobile requirement
- [maps.md](maps.md) — offline town pack for dead zones

## Sources

`docs/MOBILE.md` (doctrine + budgets + test matrix).
