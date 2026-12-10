# Help, close by: access to care, safety, legal help, and institutions

> Status: design brief + application (`../app/index.html`, "Help, close
> by" panel + sticky Help button), Phase 0. US numbers below (911, 988,
> 211…) are real and must be re-verified and localized at every deployment.
> This platform connects people to help — it is not itself a therapist,
> a lawyer, or the police, and it must never pretend to be.

## 1. The principle: a village knows where help lives

In a village, you don't search the internet in a crisis. You know who
to knock on. MaiCity's job is to make that knowledge universal and
instant: **three taps or fewer, from anywhere in the app, to a real
human or institution — in your language, at your reading level, free.**

Help is not a page. It is a standing feature of the village square:

- A permanent **💛 Help** button (sticky, thumb-reachable, screen-reader
  labeled) on every screen — including meeting night, kid spaces, and
  the public portal.
- A **local directory of care** maintained by named hosts (not scraped,
  not stale): every entry shows *who maintains it and when it was last
  checked* ("Checked this month by June, clerk's office"). A phone
  number nobody has dialed in two years is a liability, not a resource.
- **Warm handoffs over links.** Wherever possible a host walks you —
  literally in the app: "June can sit with you while you call" beats a
  bare URL. Links are the floor, not the ceiling.

## 2. Sort help by urgency, not by institution

People in trouble don't think in org charts. The router asks one
human question — *"What's happening right now?"* — and sorts:

| Situation | Route | Design notes |
|---|---|---|
| **Danger right now** — someone hurt, fire, crime in progress, medical emergency | **911** (call) | One tap, huge, never buried, never behind a menu. Location shown back ("you're near Elm St") so a child or a panicked adult can read it to the dispatcher. |
| **Mental-health crisis** — suicidal thoughts, panic, can't stay safe | **988** Suicide & Crisis Lifeline (US call/text, 24/7, confidential); **Crisis Text Line**: text HOME to 741741; local mobile-crisis team (directory) | Plain, non-clinical language. "You don't have to be sure it's an emergency. Calling 988 is what it's for." No chatbots in crisis flows — humans only. |
| **A child may be unsafe** (see §4) | Trusted-adult routes + Childhelp **1-800-422-4453** (call/text) + county child-protection intake (directory) | Designed for the *concerned person*, adult or child. Honest about what reporting means (§4). |
| **Something online hurt a child** — grooming, asked-for photos, threats | **CyberTipline** report.cybertip.org / 1-800-843-5678 (NCMEC) + tell a trusted adult | Kid-mode card is explicit: "It's never your fault. Don't delete the messages. Tell a grown-up." |
| **Police, not emergency** — report, records, a concern, a noise, a lost item | Local **non-emergency line** (directory, tap-to-call); community-officer/host introductions; anonymous tip options where they exist | Distinguish crisply from 911 so people neither under- nor over-call. For people afraid of police contact, the same card offers the **victim advocate, mediator, and restorative options** alongside — choice is part of safety. |
| **Legal trouble** — eviction, benefits denied, wages, custody papers, immigration questions | **Legal aid directory** (e.g. LawHelp.org to find local aid), library attorney office-hours (directory), tenant/renter info cards | The app gives *information and routing, never legal advice*, and says so in plain words on every legal card: "This is general information, not legal advice. A legal-aid lawyer can look at your papers free." Hosts never interpret documents. |
| **Everyday survival** — food, housing, utilities, medicine, a ride to the clinic | **211** (dial 2-1-1, United Way — local services, 24/7, multilingual); food shelf, shelter, clinic, library social worker (directory); SAMHSA **1-800-662-4357** for substance-use help | The most-used card, not the least. Everyday help is where trust in the village is earned long before a crisis. |
| **Just worried, not sure** | "Talk it through with a host" — clerk's office / greeter, in person or in app | A real person helps sort it. This is the village answer to "is this serious enough?" — yes, bring it to the table. |

## 3. How it feels: care UX rules

1. **Speed beats completeness in a crisis.** Emergency card is one tap
   to 911. No interstitials, no login, no "are you sure?"
2. **Say the quiet parts.** "Confidential." "Free." "You can hang up
   anytime." "You don't need to be sure." Fear of cost, judgment, or
   commitment is the top reason people don't call — the card answers it.
3. **Your language, your level.** Every card in the deployment's
   languages; kid mode (§4) is icon-first, short words, read-aloud
   friendly. A help card a frightened nine-year-old can't parse has failed.
4. **Works offline and on paper.** The directory syncs for offline use;
   a printable "fridge card" (the same six routes, big type) lives at
   the library, school, and clinic. Crises don't wait for signal.
5. **Follow-through, gently.** After a non-emergency ask: "Did you reach
   them? 💛" — answered only by the person, never surveilled. If not,
   a host follows up. Care loops close or they weren't care.
6. **Hosts know their edge.** Greeters/hosts are trained in *welcome and
   routing*, with scripts and escalation paths — explicitly not
   therapists, lawyers, or investigators. "Here's what I can do: sit
   with you, call with you, walk you over" is the superpower.

## 4. Children: a protected, first-class layer

Children will find this app — at school, at the library, over a
parent's shoulder. Design as if a worried eight-year-old opens it
alone at midnight, because one will.

**Kid mode ("For kids 💛")** — a persistent, obvious switch to simpler,
icon-led, read-aloud language:

- "Big feelings? Scared? Hurt? **Tell a grown-up you trust.**"
- Worries named in kid words, each with *who to tell* and *what happens
  next*: "Someone hurt you or scares you" → teacher, counselor, nurse,
  librarian, a host — or Childhelp 1-800-422-4453, call or text, people
  who help kids, day or night.
- "Someone online asked you for pictures or a secret" → it's never your
  fault, don't delete the messages, CyberTipline + a trusted grown-up.
- "You or a friend feel like hurting yourselves" → tell a grown-up
  *right away*, and 988/Text Line also answer kids and teens.
- "It's okay to tell even if someone said not to. Especially then."

**Safety architecture for minors (non-negotiable):**

- **No adult↔child private messaging, ever.** Adults and minors meet
  only in hosted, visible, moderated spaces (the village equivalent of
  speaking in the room, not in a hallway). Serendipity/welcome
  introductions involving minors go through hosts and guardians.
- **Minimal data.** No under-13 accounts without guardian consent
  (COPPA-aligned); no precise-location sharing by default for anyone,
  enforced for minors; no behavioral tracking of children, period.
- **Trusted-grown-up network, localized:** the directory names real
  local roles a child can picture — school counselor, nurse, librarian,
  clerk's-office host, coach — with photos only where those adults
  have consented to be *findable helpers*.
- **Honest limits, in kid words:** helpers who learn a child is being
  hurt may *have to* tell safety professionals — mandated reporting is
  law in most roles/states, and a child told otherwise has been lied
  to. Script: "If someone is hurting you, I can't keep that secret,
  because keeping kids safe matters more. I will stay with you while
  we tell the people whose job is keeping you safe." Grown-up hosts are
  trained in exactly this conversation; no improvising.
- **Youth-facing hosts** pass background checks and safeguarding
  training, are named and accountable, and work in pairs/visibility —
  the village version of two-adult rules everywhere children gather.

## 5. The institutional network: who keeps the directory alive

Help access fails when it's a static page. It works as a **care
circle** with named owners:

- **Clerk's office (publisher):** owns the directory, the 211/988/911
  front cards, and the monthly re-verification (someone dials every
  number, quarterly, and dates it).
- **School counselor + nurse:** kid routes, trusted-grown-up list,
  CyberTipline guidance, first-meeting introductions done right.
- **Library (the village's front porch institutions):** office hours —
  legal-aid nights, benefits help, a social worker's drop-in hours —
  listed as events in the app where they already happen in person.
- **Clinic / public health:** mental-health and substance-use routes,
  mobile-crisis number, "what happens when you call" explainers.
- **Legal aid + tenant orgs:** reviewed info cards, office-hour
  schedules, immigration-legal referrals with extreme care about
  confidentiality (no status data collected by the app, ever).
- **Police community liaison + victim advocate + mediators:** listed
  side by side, introduced as neighbors with distinct jobs; restorative
  and mediation options presented as real alternatives, not afterthoughts.
- **Faith and mutual-aid networks:** food, rides, emergency cash —
  listed with the same verification rigor as formal services.

Each partner reviews *their own card*. The app never summarizes a
service it hasn't had reviewed by that service.

## 6. Boundaries & ops (the unglamorous essentials)

- **No advice beyond routing.** Legal info ≠ legal advice; support ≠
  therapy. Every relevant card carries its honest boundary in plain words.
- **Privacy by default.** Help-seeking is never logged as engagement,
  never shown to neighbors, never used for recommendations. A person's
  worst night must not become their profile.
- **Incident learning without exposure.** Hosts log *that* a route
  failed ("number disconnected") and fix the directory — never who
  asked, unless the person asks for follow-up.
- **Training & care for helpers.** Greeters/hosts get safeguarding,
  crisis-routing, and de-escalation training; they debrief in circle;
  nobody carries a suicidal caller's story alone.
- **Review cadence:** directory monthly, kid cards with educators each
  school year, legal cards with legal aid before every publishing,
  full safety review before any launch with minors enabled.

## 7. Build order

1. **Now (application):** Help panel with category router + kid mode,
   tap-to-call real lifelines, sticky 💛 Help button. Sample local
   directory entries labeled as sample entries to localize.
2. **Phase 1:** verified local directory (911/988/211 front cards
   fixed; everything else host-maintained), trusted-grown-up list,
   offline/print fridge card. No minor accounts until safeguarding
   review passes (§4/§6).
3. **Phase 2:** warm handoffs (host-sits-with-you), office-hours events,
   follow-up "did you reach them?" care loops, partner-reviewed cards.
4. **Only with partners:** any two-way messaging with institutions —
   inside their systems and policies, never invented by us.

The test is simple: a scared kid, a panicked parent, and a newcomer
who doesn't know a soul in town should each reach real help in under
a minute — and feel, in the reaching, that the village was expecting them.
