# MaiCity experience brainstorm: cool, epic, and for everyone in the room

> Status: concept + working prototype (`../prototype/index.html`), Phase 0.
> Ground rules from `plan.md` still bind every idea below: cite-or-silence,
> brief-don't-decide, humans own the record, no member-to-member channels
> (open-meeting law), WCAG 2.2 AA or it doesn't ship.

## The north star

**The meeting is the show. MaiCity is the stage crew, the memory, and the
replay system — and everyone in the community can touch it.**

Today the council week leaks at every joint (plan.md's loop): the packet is
unread, the decision is forgotten, the motion vanishes, the resident hears
nothing. The boring fix is forms. The epic fix is to make each joint a
moment people *feel*: preparation that feels like a runway, a vote that
lands with a gavel stamp, history you can scrub like a video, a promise
you can watch get kept.

Delight here is not decoration. It is the delivery mechanism for trust:
a citation you can pop open, a motion you can watch move, a budget move
whose tradeoff you can *see*.

## Five principles

1. **Play at the edges, gravity at the center.** The public record is
   serious and never gamified. The journey *to* and *from* the record —
   preparing, exploring, following up, asking — is where touch, motion,
   and surprise live.
2. **Five doors, one ledger.** Member, clerk, staff/attorney, resident,
   press each enter through their own door (their job, their fear —
   plan.md's table). Behind every door is the same Council Ledger, so
   anything anyone does shows up everywhere it should.
3. **Visual is information, not wallpaper.** A progress ring that means
   "you have read 6 of 9 items, 2 have missing numbers." A timeline that
   means "this riverfront decision happened in 2022, and here is why."
   If removing the animation loses no information, it goes.
4. **Accessible is the wow.** Keyboard-first, screen-reader announcements
   for live events, color *and* icon *and* text (never color alone),
   `prefers-reduced-motion` honored, plain language at every door. For a
   resident using a screen reader at midnight, calm clarity *is* the
   spectacle.
5. **Honest gaps are a feature.** The "what the briefing could not
   determine" box, the unreadable-scan badge, the overdue motion in red —
   the system shows its seams. That honesty is what makes a clerk trust it
   with legal records.

## The loop, stage by stage — signature moments

| Stage | Signature moment | Who feels it |
|---|---|---|
| **Prepare** | **Prep runway** — the packet briefing as a 20-minute guided runway: each agenda item a card (decides / costs / asks), a progress ring, citation chips that pop the exact source page open, and a "couldn't determine" honesty box | Member |
| **Prepare** | **Packet builder in one flow** — agenda, reports, packet PDF, and public posting assembled like a single assembly line, with a notice-deadline warning light | Clerk |
| **Meet** | **Live Meeting Mode** — a calm, big-type ambient screen: current item, one-tap motion/second/roll-call, timestamp tied to video. A vote lands with a **gavel stamp** animation and writes itself into the Ledger instantly | Clerk, room |
| **Meet** | **Public comment river** — comments arriving before/during the meeting flow in, duplicates visibly merge into one grouped bubble with a count, themes surface without flattening voices | Mayor/chair, resident |
| **Decide** | **Decision time machine** — scrub a timeline ("the riverfront, 2022") and watch motions, votes, and reasoning reassemble; ask in plain language, get the decision *and the why*, linked to minutes and the video moment | Member, press |
| **Decide** | **Budget seesaw** — drag money between lines and watch the tradeoff bar tip; save the scenario and attach it to a motion | Member, staff |
| **Follow through** | **Mission board** — every passed motion becomes a mission card: owner, deadline, status. Overdue missions surface at the top of the *next* agenda. "Done" gets a stamp, not a shrug | Everyone |
| **Report** | **30-second answer** — a resident or reporter types "how did my member vote on the levy?" and gets a plain-language answer with permanent links, in English or their language | Resident, press |
| **Report** | **Parcel Lens** — tap a property, see zoning, permits, complaints, and council history on one pin | Resident, member |

## Signature interactions (the ones worth prototyping first)

1. **Citation pop.** Every AI claim carries a chip `[p.14]`. Tap it: the
   packet page slides in, the sentence highlights. No citation, no claim —
   and the interaction *proves* it.
2. **Gavel stamp.** Calling a vote stamps the motion into the record with
   a physical-feeling stamp (respecting reduced-motion settings). The same
   stamp later marks a mission "done." One gesture, whole loop.
3. **Time machine.** Decision Memory as a scrubber, not a search box:
   dragging through years re-lights the decisions a question touches.
4. **Mission board.** Motion Tracker as a board the whole town can watch:
   owners and deadlines public, overdue items impossible to miss.
5. **Five doors.** One switcher — Member / Clerk / Staff / Resident /
   Press — that reshapes the home screen to that person's job and fear.
   The prototype leads with this.
6. **Budget seesaw** and **Parcel Lens**: the two "wow, I can *do* that"
   moments for budget night and land-use night.

## The community layer (everyone can play a part)

- **Demo City sandbox** — a fictional council with a messy scanned packet,
  a contested vote, and a resident thread. Anyone can break it, poke it,
  and learn the loop in ten minutes without touching a real record.
- **Packet bake-offs** — the public evaluation set (plan.md trust rule 5)
  as a friendly, scored exercise: brief this packet, we'll show the
  clerk-checked answers and your citation accuracy. Trust made playable.
- **Contributor quests** — scoped, finishable missions sized for
  volunteers: one importer, one translation, one Parcel Lens layer for
  one county, a clerk-advisory session. Good-first-issue labels, fast kind
  review, a maintainer ladder (FOUNDATION.md governance).
- **Clerks as co-designers, not users** — a clerk advisory group reviews
  prototypes like this one and kills anything that makes a clerk's week
  harder. Their stamp of approval is the real gamification milestone.

## Visual language (direction, to be tested with clerks)

- **Civic dawn palette:** deep ink navy (the record), warm gavel amber
  (action/decision), river teal (flow/follow-through), paper white
  (public documents). Dark, calm **meeting mode** for the chamber screen;
  light, high-contrast **public mode** for residents.
- **Motion with meaning:** stamp = recorded, river = arriving input,
  scrubber = history, seesaw = tradeoff. Everything reduced-motion safe.
- **Type that reads aloud:** large, plain-language headlines; numbers
  always paired with words ("$48k — about 0.4% of the road budget").

## Anti-patterns we will not ship

- No streaks, points, or leaderboards attached to voting or public comment.
- No confetti on ordinances. Gravity at the center, always.
- No member-to-member chat or threads (serial-meeting risk, plan.md).
- No AI vote recommendations, ever; staff's recommendation labeled as staff's.
- No engagement bait: no infinite feeds, no notification spam to residents.

## Bets, ranked (wow × trust ÷ cost)

| Bet | Wow | Trust | Cost | First test |
|---|---|---|---|---|
| Five Doors home + loop stepper | High | High | Low | This prototype; 3 clerks, 10-min hallway test |
| Citation pop in Packet Copilot | High | Highest | Medium | Wedge spike on real public packets; Gate 1 backtest |
| Gavel stamp / Live Meeting Mode | High | High | Medium | Shadow-mode one real meeting (Phase 2) |
| Mission board | Medium | High | Low | Track one real motion vote→done (Gate 2) |
| Decision time machine | High | Medium | Medium | Backfilled minutes; "we already decided this" catch |
| Budget seesaw | High | Medium | Medium | Only when a pilot council asks by name (plan.md) |

**Kill criteria** inherit plan.md's: a module unused by the pilot council
within a quarter of shipping leaves the default install. Delight that
doesn't serve the loop gets cut like anything else.

## Try it

Open `prototype/index.html` in any browser (no server, no dependencies,
works offline). Switch doors, walk the loop, call a vote, drag the
budget seesaw, scrub Decision Memory. Every interaction writes to the
same mock Ledger — that *is* the product thesis, made touchable.
