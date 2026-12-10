# Mobile-first: designed for the phone in every pocket

> Most people no longer use laptops as their primary computer — and in
> a small town, the phone *is* the computer: shared, prepaid data,
> older Android, cracked screen, bright sun at the bus stop. MaiCity
> is therefore framed and targeted **mobile-first**: the phone
> portrait experience is the product; larger screens are the same
> town, expanded — never the source of truth.

## 1. Reference reality (design for this person)

- **Devices:** low/mid Android (Moto-G class) and small iPhones are
  the baseline; flagship phones get the *enhanced* tiers (GPU sky,
  3D flyovers) via the tier probes already built — never a different app.
- **Constraints:** metered data, intermittent signal (dead zones are
  features of the terrain, not edge cases), battery/heat limits,
  shared devices, accessibility needs across ages.
- **Contexts:** one hand, one thumb, glare, noise, a child pulling at
  your sleeve, a meeting starting in two minutes. If the flow needs
  two hands, hover, or patience — it fails here first.

## 2. Principles

1. **Phone portrait is the canonical layout.** Every surface must
   complete its job in one column, thumb-reachable. Desktop/chamber
   views *expand* (multi-column, big type for projection) — they
   never gate content the phone lacks.
2. **Bottom navigation, thumb zone.** Home · Doors · Map · Build ·
   Help (built in `app/`): the five verbs of town life, always
   reachable without stretching a thumb to the top corner. The
   floating 💛 Help button yields to the nav on small screens.
3. **44px minimum touch targets, 16px inputs** (no iOS auto-zoom),
   generous spacing, nothing hover-only — every gesture has a button
   equivalent.
4. **Content priority on small screens:** *do* before *admire* —
   help, requests, doors, and the map come first; GPU spectacle
   (particle sky, constellation drift) degrades by device tier and
   pauses off-screen, on low battery hints, and under data-saver.
5. **Offline is a feature, not a fallback:** PMTiles town pack,
   local-first sync queues (STACK.md §4), printable fridge card —
   the town works in the dead zone by design.
6. **Data frugality:** shell JS stays lean (GPU layers lazy-load on
   capable devices), images are the town's own lightweight assets,
   and every heavy visual has a calm-tier twin (GPU.md tiers).
7. **Safe-area & system respect:** notch/home-indicator padding,
   dark-mode following Meeting Mode, reduced-motion and
   reduced-data honored everywhere, screen-reader order = visual order.

## 3. Budgets (release gates, measured on reference-class hardware)

- LCP < 2.5s on throttled 4G / mid Android; initial shell JS ≤ ~200KB gz
- No layout shift on load (CLS ≈ 0); tap response < 100ms
- Constellation/particle surfaces: flagship 60fps, mid-tier ≥30fps,
  auto-degrade below that — battery % per minute reported in dev builds
- Help reachable in ≤2 taps from anywhere; a request resolved in ≤3 taps
- Works at 320px wide, 200% text zoom, and in landscape without rotation-locked flows

## 4. Information architecture on mobile

Bottom nav (Home · Doors · Map · Build · Help) + header (brand mark,
engine pill, Meeting Mode, AI engine) + sticky 💛 Help on larger
screens. Panels stack in priority order: doors → map/build → help →
memory → the rest. Nothing essential lives in hover menus, sidebars,
or multi-click dashboards.

## 5. Testing matrix (before any release)

Widths 320/360/390/430 + 768 tablet + chamber projection · low-end
Android emulator *and* one real low-end device · VoiceOver/TalkBack
pass on the five core flows · reduced-motion + reduced-data +
dark-mode passes · airplane-mode pass (records, map pack, help
directory all usable) · one-handed task tests with residents:
find help (<10s), answer "how did my member vote" (<30s), resolve a
request (<3 taps).

## Connections

- [GPU.md](GPU.md) — device tiers govern visual richness on mobile GPUs
- [STACK.md](STACK.md) §1/§3 — PWA shell choice exists partly for this audience
- [MAPS.md](MAPS.md) — offline PMTiles + PostGIS: the map that works in dead zones
- [HELP.md](HELP.md) — help in ≤3 taps is a mobile requirement first

## Sources

Repo audit of `app/index.html` at phone widths (2026-12-12) + the
research bases in GPU.md/STACK.md/MAPS.md; budgets follow standard
web-vitals practice (state thresholds, measure on reference hardware).
