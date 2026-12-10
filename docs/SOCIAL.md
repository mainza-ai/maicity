# MaiCity as a civic social network: fun, personal at every door, productive for the city

> Status: design brief + application (`../app/index.html`, "City social
> graph" + "Civic Passport" panels), Phase 0. It extends
> [EXPERIENCE.md](EXPERIENCE.md) and is bound by plan.md: cite-or-silence,
> brief-don't-decide, humans own the record, no member-to-member channels
> (open-meeting law), WCAG 2.2 AA or it doesn't ship.
>
> **Vibe shift:** [RELATIONSHIPS.md](RELATIONSHIPS.md) now leads — people,
> flow, and serendipity first; the ledger/governance language in this doc
> and EXPERIENCE.md is plumbing that serves relationships, not the point
> of the product.

## 1. The thesis, stated plainly

The ultimate social network for a city is not a feed. **It is a shared
memory with a pulse**: everyone in the community — member, clerk, staff,
resident, press, newcomer, kid — connected not to *influencers* but to
*places, motions, parcels, and promises*, and able to watch the town work.

Existing social networks optimize for attention extracted from people.
MaiCity optimizes for **questions resolved, promises kept, and people who
had never been heard before being heard once** (plan.md Pain 13). Fun is
the delivery mechanism: exploration, collection, ritual, and recognition
make civic work feel like play — while the record at the center stays
grave, cited, and human-owned. Play at the edges, gravity at the center.

## 2. The Jobs test

"As if creating a work of art for Steve Jobs" translates, concretely, to
five disciplines — none of them decoration:

1. **Simplicity is the hardest feature.** One job per screen. The vote
   stamp is one tap. The 30-second answer is one question. If a resident
   needs a manual, we failed.
2. **End-to-end ownership.** We own the loop (prepare → meet → decide →
   follow → report) the way Apple owned music → sync → device. A motion
   born in Live Meeting Mode is the same object on the mission board, in
   Decision Memory, and in the resident's feed. No exports, no seams.
3. **Insane attention to detail.** Motion that means something (stamp =
   recorded, river = arriving input, seesaw = tradeoff). Type that reads
   aloud. Numbers always paired with words. Empty states that teach.
4. **Say no to 1,000 features.** The social layer ships only what makes
   the city more productive. Every added surface must kill a pain in
   plan.md or it doesn't ship.
5. **Taste is a feature.** Calm defaults, opinionated hierarchy, nothing
   blinking that doesn't deserve to. The chamber screen should feel like
   a great instrument, not a slot machine.

## 3. The social graph is made of civic objects, not followers

| Graph edge | Means | Why it's productive |
|---|---|---|
| Person → **Motion / project** | "I follow the riverfront repairs" | Feed of status changes, not opinions |
| Person → **Parcel / place** | "My street, the Elm St resurfacing" | Hyper-local relevance; Parcel Lens |
| Person → **Agenda item** | "I'm commenting on 4B" | Public comment, grouped duplicates |
| Person → **Question** | "I asked; staff answered" | Duplicate questions merge; answers are public records |
| Person → **Decision** | "Explain my member's vote" | Decision Memory with the why attached |
| Person → **Person (collaboration)** | Clerk ↔ staff ↔ reporter workflows only | Never member↔member deliberation (open-meeting law) |

Follower counts, likes-as-worth, and algorithmic feeds are deliberately
absent. The home surface is a **my-city home**: things you follow, by
place and promise, in the order the week happens.

## 4. Every door feels unique — and special in a different way

One Ledger, five (really seven) bespoke homes. The application switches
the social home with the door; the real product goes further:

- **Member — the cockpit.** Prep runway, docket, "what's overdue that I
  voted for," and a mentor view for new members (Decision Memory as
  institutional memory). Special feeling: *calm competence* — walking in
  knowing more than the room expects.
- **Clerk — the control room.** Her week, visualized: packet assembling,
  notice deadlines lit amber→red, live capture, minutes draft waiting for
  her signature. Special feeling: *mastery made visible* — the software
  finally does the doing-twice work.
- **Staff — the expert desk.** Questions routed to the right desk,
  answered once, publicly, credited by name. Staff-report templates make
  good work structurally easy. Special feeling: *their expertise, on the
  record, un-second-guessed by machines.*
- **Resident — my street, my member.** Parcel Lens, comment that counts,
  a question answered within days (target: under five, plan.md), vote
  record in plain language. Special feeling: *the town finally talks
  back.*
- **Press — the verification desk.** Permanent links, exportable record,
  "what changed since last meeting," briefing accuracy scores. Special:
  *the PDF is no longer a wall.*
- **Newcomer / multilingual resident — the welcome desk.** Same home,
  their language first, translation as a peer contribution, plain-language
  summaries. Special: *you belong here before you understand everything.*
- **Student / first-time participant — Demo City.** The practice town:
  quests, a messy scanned packet, a contested vote. Special: *safe to
  break, encouraged to poke.*

Uniqueness is not theming. It is different defaults, different first
actions, different definitions of "done," per role — over one shared,
auditable record.

## 5. Social norms, designed — not hoped for

Norms don't emerge from moderation alone; the mechanics teach them.

**Identity with dignity.** Verified civic roles (resident of this city,
member, staff, clerk, accredited press) are badges of *responsibility*,
not rank. Constituent privacy is classified per plan.md's legal layer:
display name ≠ legal identity where the law protects it; the system
knows who is accountable, the public sees what's appropriate.

**Recognition without leaderboard worth.** Contribution stamps (below)
mark *what someone did for the town* — answered a question well, clerk-
reviewed a briefing, translated a notice — never how popular they are.
No public score. Recognition is specific, kind, and human (a clerk's
"thank you" is worth more than any badge).

**Friction where it protects.** Replies to a claim invite a citation.
During live voting, comment slows to digestible, grouped bubbles —
duplicates merge instead of mobbing. Disagreement templates ("I see it
differently because… [source]") make bridge-building the easy path.
The AI never drafts a resident's opinion; humans own their words,
exactly as humans own the record.

**Reciprocity by routing.** A resident question is routed to a desk, due
date attached, answer published to everyone who asked. Asking becomes
productive because answering is routed, credited, and remembered — the
network's job is connection to the right desk, not connection to the
loudest voice.

**Rituals over feeds.** The week has ceremonies: packet lands (prep
runway opens), meeting night (live companion, gavel stamp), the morning
after (plain-language recap), Sunday follow-through (missions checked,
overdue surfaced). Rituals create rhythm without addiction loops.

**No engagement bait.** No infinite scroll, no streaks on civic duties,
no notifications engineered to pull. A resident is notified when *their
thing* updates — their motion, their parcel, their question — and
otherwise left in peace. Productivity over time-on-app, always.

## 6. Fun mechanics that serve the loop (and their guardrails)

- **Civic Passport** *(in application)*: stamps earned by *doing* — call a
  vote, pop a citation, move the budget, find a decision, close a
  mission, ask a question, walk a new door. Collection drives exploration
  of the whole loop; stamps are private-by-default, shareable if the
  person chooses, and meaningless as status.
- **Missions** (Motion Tracker): promises with owners and deadlines.
  Watching one reach "done" is the town's version of a level-up —
  because it *is* progress, not a depiction of it.
- **Quests in Demo City**: scoped, finishable challenges (brief this
  packet; find the 2022 riverfront decision) that teach the real product
  and feed the public evaluation set.
- **Seasonal town moments**: budget season (seesaw tournaments with
  clerk-checked assumptions), back-to-school parcel hunts, translation
  nights. Time-boxed, opt-in, never attached to votes or comment worth.
- **The gavel stamp** stays the signature gesture: one physical-feeling
  action meaning *this is now the record* — and later, *this promise is
  kept*. Few apps get a gesture that sincere.

Guardrail for all of it: if a mechanic ever touches the worth of a vote,
a comment, or a person's standing, it's cut. Fun explores; the record
decides.

## 7. Productivity is the north star metric

Not DAU, not time spent. Measured in public (plan.md): prep time halved;
minutes published materially faster; 100% of passed motions owned and
dated; median resident response under five working days; briefing
accuracy with no material clerical errors — plus the social layer's own:
questions answered once-for-everyone (duplicates merged), participation
breadth (first-time commenters, languages served), and missions closed
on time. A week where those move is a fun week, even if nobody opened
the app for delight.

## 8. Risks this design must answer

- **Serial-meeting exposure**: any person→person channel among members is
  a legal hazard. Member→staff Q&A is public; member↔member deliberation
  features do not exist, and docs say why (plan.md legal guardrails).
- **Data classification**: constituent messages may be government data
  with real protections; classification is per-jurisdiction config,
  reviewed with the pilot city attorney in Phase 1.
- **Harassment & pile-ons**: verified identity, duplicate-merging,
  slow-during-vote, clerk moderation with appeal and audit trail.
- **Gamification trivializing governance**: stamps celebrate *exploration
  and contribution*, never positions taken. See §6 guardrail.
- **Founder-as-brand**: the social layer must survive moving to a neutral
  host (FOUNDATION governance); recognition belongs to clerks and
  contributors, not to a persona.

## 9. Build order for the social layer

1. **Now (application)**: five doors, my-city home, follow-a-motion,
   community board, Civic Passport stamps — all Demo City data, all one shared record.
2. **Phase 1**: real identity roles + question routing (resident ask →
   clerk desk → public answer) on the wedge; measure response time.
3. **Phase 2**: Live Meeting Mode social moments (comment river, gavel
   stamp), mission board public, first passport season in Demo City.
4. **Only when a pilot asks**: budget-season events, Parcel Lens social
   layers, student quest packs.

Each step inherits plan.md's gates: if the clerk says it adds work, it
doesn't ship. Fun that costs the clerk time is not fun, it's decoration.
