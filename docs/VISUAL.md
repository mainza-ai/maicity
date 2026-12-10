# Visual standard: stunning, on purpose

> The bar, in one sentence: **every screen should be frameable** — a
> screenshot you'd proudly show a stranger as proof of craft — while
> remaining calm, legible, and usable by a tired resident on a phone,
> a screen reader, and a projector in a council chamber. Stunning is a
> *property of the system*, not a coat of paint: tokens, motion,
> typography, and one signature scene, applied everywhere.

This extends [EXPERIENCE.md](EXPERIENCE.md) §"Visual language" and is
bound by its rules: visual = information, `prefers-reduced-motion`
honored, WCAG 2.2 AA, gravity at the center.

## 1. What "stunning" means here (the level, defined)

We brag with restraint. Four signatures must be unmistakable:

1. **A place, not a dashboard.** The hero is a drawn town at civic dawn —
   river, hills, rooftops, a rising sun — because the product is a
   village, not a SaaS console. Illustration is warm, flat, and
   geometric, drawn in code (SVG) so it's crisp at any size and weighs
   nothing. Every deployment's town can redraw its own skyline.
2. **Light that changes with the room.** **Daylight** (paper, ink navy,
   gavel amber, river teal) for residents at home; **Meeting Mode**
   (deep chamber navy, amber accents, big calm type) for the room
   screen and tired evening eyes. One toggle, whole app transforms —
   demonstrating mastery of a token system, not two designs.
3. **Motion with meaning, everywhere.** Stamp = recorded. River flow =
   the week moving (the loop bar is a river, filling shore to shore).
   Cards arrive with a soft rise on scroll. The passport stamp *shines*
   when earned. Nothing moves to be noticed; everything moves to say
   something. Reduced-motion users get the same information, still.
4. **Type with a voice.** Huge, plain headlines that read aloud
   ("One council week. Five doors in."), numbers married to words
   ("$48,000 — about a quarter of the harbor reserve"), and small-caps
   amber labels as the recurring signature. If the hierarchy works in
   grayscale at arm's length, the color is celebration, not crutch.

## 2. The token system (so every surface is one system)

```
--ink / --ink2      the record (deep navy)        #10233f / #1b3a66
--amber             the gavel (action, decision)  #e8a33d
--teal              the river (flow, follow-up)   #12808a
--paper / --card    daylight surfaces             #f7f4ec / #fffdf7
night: paper→#0d1826, card→#16283d, ink→#eef2f7 (Meeting Mode only)
```

Rules: color always pairs with icon + words (never color alone);
contrast AA minimum in both themes; elevation via layered soft shadows,
not borders alone; radius generous (18px) — the village is round-cornered,
the record is square only where gravity demands (the stamp).

## 3. Surface-by-surface bar

- **Hero / first screen:** the dawn scene + one sentence + one action.
  Frameable on its own. No stats, no carousel, no modal popups.
- **Doors & loop:** pill doors and numbered steps behave like a town
  map legend — instantly scannable, satisfying to press.
- **Signature cards:** each gets *one* delightful mechanic (citation
  pop, gavel stamp, seesaw tip, passport shine) and otherwise stays
  quiet. One flourish per card, maximum.
- **Meeting Mode:** the chamber screen — largest type in the product,
  current item only, vote tallies readable from the back row, auto-dim
  compatible. If it doesn't work projected, it isn't done.
- **Print/export ("fridge card"):** the help routes and the week recap
  at 200% type, black on white, one page. Stunning includes surviving
  a photocopier.

## 4. Motion budget

| Motion | Means | Duration |
|---|---|---|
| Card rise on scroll | "this just became relevant" | 350ms ease-out, once |
| River fill (loop) | the week progressing | 400ms |
| Gavel stamp | **recorded** | 350ms, overshoot once |
| Passport shine | earned | 500ms sweep, once per stamp |
| Dawn drift (hero layers) | the town breathing | 24s loop, ±8px, subtle |

Hard rules: `prefers-reduced-motion` disables all of it to instant;
nothing animates on a loop that carries information; no parallax
gimmicks on scroll-jacking pages. Motion is a courtesy, not a tax.

## 5. Imagery direction

Flat, warm, geometric SVG scenes only — town skylines (redrawable per
deployment), river, hills, a meeting table from above. No stock photos
of smiling hands over laptops; no purple gradients; no emoji-as-icons
in the real product (the application's emoji are placeholders for a
drawn icon set — line icons, same optical weight as type). Photography,
when residents contribute it (their street, their parcel), sits inside
the token frame like a picture in a shared album.

## 6. The brag test (how we know we hit the level)

Before any surface ships, answer yes to all five:

1. Would we put this screenshot on the project wall without embarrassment?
2. Does it still work muted — grayscale, night-expanded, reduced-motion?
3. Can a first-timer find the one action in three seconds?
4. Does it look like the *same town* as every other surface?
5. Is the prettiest thing on screen also the most important thing?

If #5 is ever no, we repaint. Beauty that outranks meaning is decoration;
beauty that *is* the hierarchy is craft. That distinction — intelligence
you can see — is what we brag about.

## 7. In the application now

- Dawn hero: layered SVG hills/river/sun behind the headline.
- **🌙 Meeting Mode toggle** (header): whole-app dark chamber theme
  from the same tokens; `?night` in the URL opens in it directly.
- Scroll-reveal rises on cards; passport stamps shine when earned;
  the loop bar is a filling river. All motion stills under
  `prefers-reduced-motion`.
