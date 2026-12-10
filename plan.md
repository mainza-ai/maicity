# MaiCity: A Plan to Fix How City Councils Work

Version 2. Same mission, sharper thesis, a real architecture spine, legal guardrails, a pilot playbook, and a 90-day plan with stage gates.

## What changed in this version

- Added a one-line thesis and a single shared spine (the Council Ledger) that every module reads and writes.
- Added the people we build for. The clerk is the champion, not an afterthought.
- Added three pains the first draft missed: bad staff reports, the clerk's workload, and residents who cannot get in the room.
- Added trust rules for the AI, and legal guardrails (Minnesota first, verify with counsel).
- Fixed a contradiction: a five dollar VPS can run the app, not a local language model.
- Replaced "ten modules" with a gated build order and kill criteria, so a small team ships the thing that matters first.
- Added a pilot playbook, metrics with baselines, sustainability, a risk table, and a week by week 90-day plan.
- Flagged a naming conflict across the three docs (MaiCity in this plan, OpenGavel in FOUNDATION.md and README.md). Decision needed in week 1.

## The thesis

A city council runs on a weekly loop: prepare, meet, decide, follow through, report. Every pain in this plan is a break in that loop. Today the loop leaks at every joint: the packet is unread, the decision is forgotten, the motion vanishes, the resident hears nothing.

MaiCity closes the loop. One open source system, one shared record, one council that remembers what it did.

**One line:** MaiCity is the memory and follow-through layer for city councils, free to run and owned by the town.

## The problem

City council members are part-time people doing full-time public work with tools from the fax era. They have day jobs. The packet lands days before the meeting and runs hundreds of pages. They vote, then the vote vanishes. Residents write in and hear nothing. The public cannot follow what happened. And the software that could fix any of it is priced for big cities, not small ones.

MaiCity fixes the work, not the website. It is open source, so any council on the planet can run it, shape it, and improve it. A small pilot city — about 16,000 people — is where it starts. It is not where it ends.

## Who we build for

Six people touch the loop. Each has a different job and a different fear.

| Person | What they need | What they fear |
|---|---|---|
| Council member | Walk in prepared in 20 minutes, not 6 hours | Looking uninformed, or being steered by a summary |
| Clerk | Less manual assembly, faster minutes, clean records | A new system that adds work or creates a records problem |
| City manager and staff | Fewer repeated questions, better decisions | Being second guessed by a machine |
| Mayor or chair | Shorter meetings, orderly comment | Losing control of the room |
| City attorney | Legal compliance, an audit trail | Open meeting violations, records exposure |
| Resident and press | Plain answers, fast | Being ignored |

**The clerk is the front door and the champion.** The clerk owns the agenda, the packet, the minutes, the records, and the public notice. If the clerk's week gets easier, everything else follows. If the clerk's week gets harder, the project dies in a drawer. Every phase is designed with the clerk in the room.

## The spine: the Council Ledger

The first draft treated ten modules as ten products. They are not. They are ten views of one record.

The Council Ledger is the single source of truth: meetings, agenda items, documents, motions, votes, ordinances, action items, messages, and the links between them. Every module reads from it and writes to it.

- Packet Copilot reads the documents and the item history.
- Decision Memory searches the motions, votes, and reasoning.
- Motion Tracker owns the action items that come out of motions.
- Vote Tracker is a public view of votes.
- Constituent Inbox links messages to agenda items and decisions.

Why this matters: it prevents ten silos, it makes the second module cheap once the first exists, and it makes the whole thing exportable as one clean dataset.

**The hard truth about the spine: it is only as good as what goes into it.** Decision Memory and Motion Tracker are empty shells unless motions and votes are captured accurately at the moment they happen. That is why this version adds Live Meeting Mode (Pain 12) early. Capture at the source, once, and everything downstream works.

## The meeting lifecycle, and where each module acts

| Stage | What happens | Modules |
|---|---|---|
| Before the meeting | Staff write reports, the clerk builds the packet, members prepare, residents comment | Staff Report Templates, Packet Copilot, Staff Question Queue, Public Comment Manager, Parcel Lens |
| During the meeting | Motions, discussion, votes, public comment | Live Meeting Mode, Parcel Lens, Budget Simulator |
| After the meeting | Minutes, follow-through, public record | Minutes Drafter, Motion Tracker, Vote Tracker, public portal |
| Between meetings | Messages, research, drafting | Constituent Inbox, Decision Memory, Ordinance Workbench |

## Pain 1: The packet is unreadable

**The pain:** the council packet runs hundreds of pages and lands days before the meeting. Members have day jobs. They skim it at the table and vote half-blind.

**What it costs:** bad votes, long meetings, and members who defer to whoever read the most.

**The fix:** Packet Copilot. It reads the whole packet and briefs each member: what each item actually decides, what it costs, the tradeoffs, the history, and the questions staff should answer.

**Guardrails (these make or break trust):**
- Every claim in a briefing links to the exact page and passage in the packet. No citation, no claim.
- The briefing never recommends a vote. It shows staff's recommendation, labeled as staff's, and lays out the arguments on each side.
- The clerk can review and approve briefings before distribution (a setting each council can turn on).
- Members can ask follow-up questions of the packet in plain language, with the same citation rule.
- A "what the briefing could not determine" section lists missing numbers, unreadable scans, and ambiguous items. Honest gaps beat confident guesses.

**What changes on day one:** every member walks in prepared. The meeting starts at the decision, not at page one.

**How we measure it:** member self-reported prep time, percentage of items where a member asked a question already answered in the packet, and a factual error rate from clerk spot checks.

## Pain 2: Nobody remembers what was decided

**The pain:** a new member asks about the riverfront and nobody can say what was decided in 2022, or why. Staff re-researches settled questions. Old fights get re-litigated because the reasoning was never written down in a findable place.

**What it costs:** months of repeated work, and decisions that drift because the reasons behind them are lost.

**The fix:** Decision Memory. Every vote, motion, and ordinance, searchable, with the reasoning attached. Ask a question in plain language, get the decision and the why, with links to the minutes and video moment.

**Solving the cold start:** a memory with nothing in it is useless on day one. Backfill the last two to five years of minutes and packets at install. The first magic moment should be "I asked about the riverfront and it knew," not "check back in a year."

**What changes on day one:** a new member gets up to speed in an afternoon instead of a year.

**How we measure it:** time for a new member to answer a history question, and the count of "we already decided this" catches.

## Pain 3: Votes vanish after the meeting

**The pain:** a motion passes. Then nothing tracks it. Nobody owns the follow-through, nobody knows the deadline, and six months later someone asks what happened to it.

**What it costs:** the council looks like it does not mean what it votes. Residents notice.

**The fix:** Motion Tracker. Every motion passed gets an owner, a deadline, and a status the whole council can see. Owners get reminders. Overdue items surface at the top of the next agenda.

**What changes on day one:** the next meeting opens with what got done, not with what got forgotten.

**How we measure it:** percentage of passed motions with an owner and a date, and percentage completed on time.

## Pain 4: Residents write in and hear nothing

**The pain:** emails, calls, social media, and hallway conversations pile up in no order. The same question arrives five times. Some residents get answers, some get silence, and nobody can tell which is which.

**What it costs:** trust. A resident who is ignored once stops showing up.

**The fix:** Constituent Inbox. Every message in one place, tagged by topic and ward, duplicates collapsed, replies drafted from the city's actual positions in Decision Memory. A human reviews and sends. The AI never replies on its own.

**Guardrails:** constituent data classification matters here (see Legal guardrails). Replies cite the decision or document they draw from.

**What changes on day one:** every message gets an answer, and the council can see what the town is actually asking about.

**How we measure it:** median days to first response, and percentage of messages answered at all.

## Pain 5: The budget is a wall of numbers

**The pain:** the budget is line items with no tradeoffs visible. A member wants to move money and cannot see what breaks. Amendments are guesses made live at the table.

**What it costs:** money moves blind, or it does not move at all.

**The fix:** Budget Simulator. Move money between lines and see the tradeoff instantly. Cut this, lose that. Every amendment starts from facts.

**Guardrails:** it models arithmetic and stated constraints (fund restrictions, debt service, mandated spending). It does not forecast outcomes it cannot know. Every scenario can be saved, shared, and attached to a motion.

**What changes on day one:** budget night becomes a real debate instead of a rubber stamp.

## Pain 6: Ordinances are archaeology

**The pain:** drafting an ordinance means digging through old documents, copying language from somewhere, and hoping it is current. Nobody knows the history of a section or what neighboring cities did.

**What it costs:** sloppy law, slow law, and ordinances that contradict each other.

**The fix:** Ordinance Workbench. Draft with model language, compare against neighboring cities, redline changes, and see the history of every section. Flag likely conflicts with existing code.

**Guardrails:** drafts are drafts. The city attorney reviews every ordinance. The tool says so on every page.

**What changes on day one:** an ordinance draft takes hours, not weeks, and it arrives clean.

## Pain 7: Meetings drag

**The pain:** public comment repeats itself. The same staff question gets asked five times by five members. The meeting runs three hours and the decisions take twenty minutes.

**What it costs:** members burn out, residents leave early, and the public watches a council that cannot run its own meeting.

**The fix:** Public Comment Manager plus a Staff Question Queue. Comments come in before the meeting, duplicates group together, themes get summarized. Members ask staff questions in advance, and the answers are visible to everyone.

**A critical design rule (open meeting law):** the Staff Question Queue is member to staff only, with answers posted to all. It is never a discussion thread among members. Members talking to each other outside a meeting is exactly how serial meetings happen. The tool must make the legal path the easy path.

**What changes on day one:** shorter meetings, and every voice still counts.

**How we measure it:** meeting length versus decision time, and the number of duplicate questions asked live.

## Pain 8: Land-use fights start from memory

**The pain:** a zoning or development item comes up and the debate starts from what people remember about a property, not what is true about it.

**What it costs:** bad land decisions and fights that could have been settled with facts.

**The fix:** Parcel Lens. Tap a property on a map and see its zoning, permits, complaints, and council history.

**Reality check:** this depends on parcel and permit data, which lives in county GIS and city systems in a dozen formats. Start with public county parcel data and zoning layers. Add permits and complaints where the city can export them. Do not promise full coverage on day one.

**What changes on day one:** the debate starts from the same facts for everyone in the room.

## Pain 9: The public cannot follow

**The pain:** minutes are late, votes are buried in PDFs, and a resident who wants to know how their member voted has to become a researcher.

**What it costs:** the council governs in the dark, and the town assumes the worst.

**The fix:** Vote Tracker and a public portal. Every member's voting record, searchable, in plain language. Agendas, minutes, and video in one place. Every page has a permanent URL.

**What changes on day one:** any resident can answer "how did my council member vote" in thirty seconds.

## Pain 10: Small cities cannot afford the tools

**The pain:** enterprise civic software is priced for big cities. A town of 16,000 pays big-city prices or goes without.

**What it costs:** small councils stay on paper and email while big cities get the good tools. The gap grows every year.

**The fix:** open source, cheap to run. One Docker Compose command on a small VPS. No per-seat fees, no vendor lock-in, full data export at any time. A council owns its instance and its data.

**An honest note on cost:** the app, database, and search run comfortably on a small server. A local language model does not. See "AI cost and deployment modes" below. The promise is cheap, not free, and we say so plainly.

**What changes on day one:** the price of the tool stops deciding which towns get to govern well.

## Three pains the first draft missed

### Pain 11: The packet is bad before it is long

**The pain:** staff reports arrive in a dozen formats. Some bury the cost on page 14. Some skip alternatives. Some have no recommendation. No AI fixes a report that never says what it decides.

**The fix:** Staff Report Templates. A simple structured form every report fills in: the decision requested, the fiscal impact, the alternatives considered, the staff recommendation, the legal review, the deadline, and the attachments. The Packet Copilot then has clean input, and members get consistent reports even without AI.

**Why it matters:** this fixes Pain 1 at the source. It also makes the briefing more accurate, because structured fields beat extracted guesses. It is optional. Councils that do not adopt it still get briefings from unstructured PDFs.

### Pain 12: The clerk does everything twice

**The pain:** the clerk assembles the packet by hand, takes notes at the meeting, writes minutes from scratch, tracks records requests, and publishes notices. The meeting happens once. The clerk's work about the meeting happens three times.

**The fix, in three parts:**
- **Agenda and Packet Builder.** Assemble the agenda, attach reports, generate the packet and the public posting in one flow.
- **Live Meeting Mode.** A simple screen for the clerk during the meeting: the current item, a one tap motion and second, a roll call vote, a timestamp that links to the video. This is the capture point for the whole Ledger.
- **Minutes Drafter.** A draft of the minutes built from the Live Meeting record plus the recording transcript. The clerk edits and approves. Minutes are legal records, so a human always signs off.

**Why it matters:** this is the single highest value feature for the person who decides whether the project lives. It also solves the capture problem that Decision Memory and Motion Tracker depend on.

### Pain 13: Residents who cannot get in the room

**The pain:** the meeting is at 6 pm on a weekday. People work shifts, care for kids, do not speak English fluently, or use screen readers. The council hears from the same dozen people.

**The fix:** the public portal is built for everyone by default. Plain language summaries of each item, translations of the portal and notices through the same i18n layer, written public comment that counts equally with spoken comment, and WCAG 2.2 AA from the first screen.

**Why it matters:** "every voice still counts" is a promise. This is how we keep it.

## Trust rules for the AI

AI is a tool in this system, never the authority. These rules are part of the foundation contract.

1. **Cite or stay silent.** Every AI generated claim links to its source passage.
2. **Brief, do not decide.** No vote recommendations. No predictions of outcomes. Staff's recommendation is shown as staff's.
3. **Humans own the record.** Minutes, ordinances, and replies to residents are drafts until a person approves them.
4. **Show the gaps.** The system lists what it could not read or could not determine.
5. **Measure it in public.** An evaluation set of real, public packets with human checked answers, run on every model or prompt change. The score is published in the repo. A council can see how well the briefing works before it trusts it.
6. **Any model, council's choice.** Hosted model, bring your own key, or a local model. The model is a setting, not a dependency.
7. **Label AI content.** Anything generated is marked as such, with the model and date.
8. **Keep the original.** Every document keeps its original file next to its extracted text, so any claim can be checked against the real thing.

### AI cost and deployment modes

A small server cannot run a useful local language model. Be honest about three modes:

- **Mode A, hosted API with the council's own key.** Lowest setup, small per packet cost (roughly cents to a few dollars for a large packet, depending on model). Council data goes to the provider the council picks.
- **Mode B, local model on hardware the city owns.** A modest GPU machine or a workstation at city hall. No data leaves the building. Higher setup cost, no per use cost.
- **Mode C, no AI.** Everything except the briefings, summaries, and drafts works without it. The system is still a good records and follow-through tool.

The README and docs state these three modes plainly. "Cheap to run" means the base system, with AI as a choice.

## Legal guardrails (Minnesota first, then generalize)

A tool for public bodies must be safe in public law. These are design constraints, not afterthoughts. None of this is legal advice. The pilot city attorney and the League of Minnesota Cities are the right reviewers, and a short legal review belongs in Phase 1.

- **Open meeting law (Minnesota Statutes chapter 13D).** Avoid features that let a quorum deliberate outside a noticed meeting. Staff Question Queue is member to staff. No member to member chat. Document this choice in the docs so other cities can see the reasoning.
- **Government data practices (Minnesota Statutes chapter 13).** Data is public unless classified otherwise. Classify what the system stores: council business (public), constituent messages (classification varies, get it reviewed), personnel and security data (not public). The first draft's "constituent data stays private" line needs to be checked against how the law actually treats these messages.
- **Official records and retention.** Minutes and many other records have retention rules. Build retention schedules and legal hold into the Ledger. Deleting must be deliberate and logged.
- **Accessibility law.** Federal rules for state and local government web content point to WCAG 2.1 AA, and our WCAG 2.2 AA target exceeds that. Check the current compliance dates. This is a selling point: MaiCity helps a small city comply.
- **Audit trail.** Every change to a record (who, what, when) is logged and exportable.
- **Public notice.** Agenda posting must support required notice periods. The Packet Builder warns when the posting deadline is at risk.

Other states and countries differ. The legal layer is configurable per jurisdiction, and each jurisdiction's rules live in docs the community can improve.

## Architecture adjustments

The stack in FOUNDATION.md is sound. Boring technology, small surface area. These are the additions.

- **Ingestion pipeline is the hardest engineering problem.** Packets are mixed PDFs: native text, scans, tables, maps, attachments from different departments. Plan for OCR, table extraction, page level provenance, and a clear "could not read this page" state. Budget real time here. This is where most civic tech projects quietly fail.
- **Importers, not replacements.** Many councils already use an agenda platform. Build adapters that import agendas and minutes from the common ones, plus plain PDF upload and email forwarding. A council should be able to try MaiCity by dropping in a PDF, with no integration.
- **Open standards.** Use Open Civic Data identifiers for jurisdictions, and align the data model with Open Civic Data and Popolo where it fits. Interoperate with Councilmatic rather than duplicate it. Export as JSON, CSV, and PDF.
- **Postgres first, always.** Full text search, then pgvector for semantic search when the evaluation shows it helps. One database, one backup story.
- **Background jobs.** A simple queue for ingestion and AI tasks. Keep it inside the Compose stack.
- **Security basics from day one.** Role based access (member, clerk, staff, attorney, public), audit log, encrypted backups with a tested restore, dependency scanning in CI, a documented threat model, and a security policy with a disclosure address.
- **Deployment truth.** Target a small server with 2 GB of RAM or more for the base system. Say "five to ten dollars a month" and mean it.
- **MaiCity built from real shapes.** Seed data is fictional but includes a messy scanned packet, a long staff report, a contested vote, and a resident complaint thread, so the application and the evaluation set reflect real life.

## The smallest thing that matters (the wedge)

Do not start with the platform. Start with the moment of value.

**Wedge: drop in a council packet PDF, get a cited briefing in minutes.**

No accounts, no integration, no data migration. A member, a clerk, or a journalist can try it in ten minutes. If it is good, everyone wants the next thing. If it is not good, nothing else matters, and we learn that in week 4 instead of month 9.

You do not need anyone's permission to start. Council packets are public records. Build and test the wedge on real public packets from the pilot city and several similar small cities, then take the results back to the pilot.

## Build order, with stage gates

- **Phase 0, foundation (weeks 1 to 2).** Repo, license, docs, CI, Docker Compose skeleton, Code of Conduct, Security policy. A command line spike of the wedge on ten to twenty public packets. A first evaluation set. Name and license decided.
- **Phase 1, wedge and core (weeks 3 to 8).** Upload UI, cited Packet Copilot, MaiCity, core model (meetings, agendas, members, documents), data export. Clerk and member interviews. Backtest with pilot-city members on past packets.
  - **Gate 1 (end of week 6):** in a blind backtest, at least four of five members rate the briefing more useful than the raw packet, and the clerk's spot check finds no material factual errors. If not, fix before building anything else.
- **Phase 2, capture and memory (weeks 7 to 12).** Live Meeting Mode, Motion Tracker, Decision Memory seeded by backfilled minutes, basic public portal and Vote Tracker, first live pilot meeting.
  - **Gate 2 (end of week 12):** the clerk says the system saves time, not adds it. At least one real motion tracked from vote to done. At least one decision recalled that would have been re-litigated.
- **Phase 3, the clerk's week (after the 90 days).** Agenda and Packet Builder, Minutes Drafter, Staff Report Templates, Staff Question Queue, Public Comment Manager.
- **Phase 4, the rest.** Constituent Inbox, Budget Simulator, Ordinance Workbench, Parcel Lens. Each ships only when a pilot council asks for it by name.

**Kill and cut criteria.** If a module is not used by the pilot council within one quarter of shipping, remove it from the default install and move it to a community maintained folder. A small, loved core beats a large, half used suite.

## Pilot playbook: a small city

The pilot city is a real council with real packets and real meetings, not a demo — roughly 16,000 people, part-time council members with day jobs, and a clerk’s office that owns the agenda, packet, minutes, records, and notices (elections, licenses included). Pilot with care. A council has one reputation to lose.

1. **Start with the clerk, then the manager, then members.** Do not go around the clerk. Ask for an hour, show the wedge on a past packet, ask what hurts most.
2. **Backtest before the pilot.** Run Packet Copilot on three to five past pilot-city packets. Ask members to rate the briefing blind against the packet. This is low risk, high signal, and requires no change to anyone's process.
3. **Shadow mode first.** For the first real meeting, produce briefings in parallel and distribute them as an optional extra. Nothing about the official process changes.
4. **Write a one page pilot agreement.** What the council provides (packets, a point of contact), what MaiCity provides (free software, support, a fast response), what data stays where, how either side can stop at any time, and an agreement to review results together after 90 days.
5. **Involve the city attorney early.** Share the open meeting and records design choices. Their buy in is worth more than any feature.
6. **Plan B if the introduction stalls.** If the pilot city has not replied within two weeks, do not wait. Build on public packets and approach a second small city the same way: towns of similar size face identical pain. The clerk's professional network (state and regional clerk associations) is the fastest route to a pilot.
7. **Publish the story with permission.** A short, honest case study (what worked, what did not, the numbers) is the best marketing an open source civic project can have.

## What we measure

Set baselines before the pilot starts, or the results mean nothing.

| Measure | Baseline to capture | Target by day 90 (pilot) |
|---|---|---|
| Member prep time per packet | Ask each member | Down by half, self reported |
| Meeting length vs. time spent on decisions | Last 6 meetings | Shorter meetings, same or better public comment |
| Days from meeting to published minutes | Last 6 meetings | Cut materially |
| Passed motions with an owner and date | Last 12 months | 100% going forward |
| Median days to answer a resident | Sample of recent messages | Under 5 working days |
| Briefing factual accuracy | n/a | No material errors in clerk spot checks |
| Clerk hours on meeting related assembly | Ask the clerk | Down, not up |

Collect only what is needed, keep it on the city's instance, and share the results with the council.

## Community and governance

- **Start with a BDFL, plan the exit.** Mainza leads as founder, decisions in public. Write down how governance changes once there are three or more active outside maintainers, and where the project lives long term (a fiscal host or a neutral foundation) so no city worries it depends on one person.
- **Contributor path.** Good first issues, a one page "run it locally" guide, a weekly office hour, and fast, kind review. Maintainer ladder: contributor, reviewer, maintainer.
- **Where the volunteers are.** Civic tech groups, university computer science and public policy programs, and municipal staff who code. Offer real, scoped, finishable projects (an importer for one agenda platform, a translation, a Parcel Lens layer for one county).
- **Clerks as maintainers of docs, not just users.** A "clerk advisory group" of three to five clerks from different states gives the project a reality check no engineer can.
- **Trademark and name.** Open source code, protected name. A simple trademark policy stops a vendor from selling a fork as the official product.
- **Contributions and licensing.** Use a Developer Certificate of Origin from the first outside pull request, so licensing options stay clear.

## Sustainability

Open source does not mean unfunded. A project that cities depend on must outlive its founder's free time.

- **Managed hosting at cost plus a small margin.** For councils with no IT staff. The software stays fully open and self-hostable, and the hosted option funds development. Never gate features behind it.
- **Support and onboarding plans.** Data migration, training for the clerk's office, custom importers.
- **Grants.** Civic technology funders, public interest technology programs, and state and municipal associations. A pilot with numbers is the grant application.
- **Sponsorship.** Local employers and foundations, with no influence over the roadmap.
- **A fiscal host.** An established nonprofit host can receive donations and grants so the founder does not have to start an organization on day one.
- **Pricing principle, written in the repo.** The self-hosted software is free forever. Any paid service must be priced so a town of 16,000 can afford it.

## Risks and answers

| Risk | Why it matters | Answer |
|---|---|---|
| The briefing gets something wrong | One visible error can end trust in a council | Citations on every claim, clerk review option, public evaluation score, "could not determine" section |
| Open meeting law violation through the tool | Legal exposure for members | No member to member channels, attorney review, documented design |
| Clerk rejects it | The clerk decides whether it lives | Build for the clerk first, shadow mode, the clerk's week as Phase 3 priority |
| Scope sprawl | Ten modules is too many for a small team | Wedge first, gates, kill criteria |
| Bad ingestion | Garbage in, garbage briefing | Budget real time, page level provenance, honest failure states |
| Constituent data misclassified | Privacy or records exposure | Legal review in Phase 1, classification built in |
| Founder burnout | The project dies with one person | Public decisions, contributor path, fiscal host, scoped volunteer work |
| Incumbent vendors | Free and open is a threat | Interoperate, win on small cities and trust |
| Pilot stalls | No real council, no real learning | Backtest on public packets, a second pilot in parallel |
| Municipal procurement is slow | Even free tools need approval | Free to start, a one page pilot agreement, no contract needed to try |

## 90 days, week by week

- **Weeks 1 to 2:** decide name, license, and repo home. Set up the repo with CI, Code of Conduct, and Security policy. Collect 15 to 20 public packets from small cities like the pilot archetype (part-time councils). Build the command line spike: PDF in, cited briefing out. First evaluation set. Reach out to the pilot city (clerk first).
- **Weeks 3 to 4:** upload UI, Docker Compose, MaiCity seed data. Interview the clerk and three to five members about their real week. Publish the repo with a README a stranger can follow.
- **Weeks 5 to 6:** backtest with pilot-city members on past packets, blind rated. Legal review of the open meeting and data design. **Gate 1.**
- **Weeks 7 to 8:** shadow mode for the first real meeting. Start Live Meeting Mode. Begin backfilling minutes into Decision Memory.
- **Weeks 9 to 10:** Motion Tracker fed by Live Meeting Mode. Decision Memory search live on the backfilled history. Basic public portal with agendas, minutes, and votes.
- **Weeks 11 to 12:** first live pilot meeting with briefings distributed to members. Collect measures. **Gate 2.**
- **Week 13:** retrospective with the council. Publish the numbers and the case study (with permission). Release v0.1. Ask a clerk in another state to follow the README to a running MaiCity in ten minutes.

## What success looks like in 90 days

- One pilot-city meeting where every member arrived having read the briefing, not the raw packet.
- One decision found in Decision Memory that would otherwise have been re-litigated.
- One motion tracked from vote to done.
- One resident who got an answer the same week they wrote in.
- One clerk who says their week got easier.
- A public repo with a README a clerk in another state can follow to a running MaiCity in ten minutes.
- A published evaluation score and honest pilot numbers.

## Why open source

Councils are public bodies. Their tools should be public too. The same pains repeat in every council chamber on the planet, so the fix should be built once and shared everywhere. Any council can download it, run it on its own server, and improve it. Contributors are welcome: civic tech volunteers, students, other cities. The foundation (license, stack, governance, roadmap) is in FOUNDATION.md in this folder.

## Why a small city first

The pilot city is a real council with real packets and real meetings, not a demo. Building with a town of about 16,000 means building against real pain from week one: part-time members with day jobs, a clerk’s office that does everything, no IT department, and no budget for enterprise software. If it works there, it works for thousands of towns just like it.

## Decisions, with recommendations

1. **Name (decide in week 1, renaming gets costlier every week).** The three docs disagree: MaiCity here, OpenGavel in FOUNDATION.md and README.md. Considerations: OpenGavel reads civic but "gavel" is an American image, and a GitHub project (Sinforge/OpenGavel) already uses it in another space. MaiCity ties to your Mai naming, which is good for your portfolio but reads as a personal brand to a stranger, and a project meant for any council on earth benefits from a name that stays neutral if the project later moves to a fiscal host. Whichever you pick, run a quick trademark and domain check, and test it with three clerks. Then update all three docs to match.
2. **License: Apache 2.0.** Maximum adoption, patent grant, friendly to cities and vendors, and it matches Kubona. The risk is a vendor taking the code closed. Answer that risk with a trademark policy and a hosted offering, not a stricter license. If you ever prefer AGPL-3.0, choose before the first outside contribution. Use a DCO from the first outside PR either way.
3. **Repo home.** Start at mainza-ai for speed. Move to a neutral org or fiscal host once there are outside maintainers and a pilot city. Say so in the governance doc now.
4. **First pilot: a small city (about 16,000 people), clerk first.** Plan B in place: build on public packets now and approach a second similar city if no reply in two weeks.
5. **New: AI default.** Ship Mode A (hosted API with the council's own key) as the easiest start, document Mode B (local) and Mode C (no AI) from day one.
6. **New: legal reviewer.** Identify the city attorney contact and a League of Minnesota Cities contact before Phase 2.
7. **New: first importer.** Learn which agenda platform the pilot city uses and build that importer only if the pilot needs it.

## Next seven days

1. Pick the name and license. Update plan, FOUNDATION, and README so they agree.
2. Create the repo with CI, Code of Conduct, Security policy, and the README quick start.
3. Download 15 to 20 public council packets from small cities like the pilot archetype, including a few that are scans.
4. Build the command line spike: PDF in, cited briefing out. Write the first ten evaluation questions with answers checked by hand.
5. Email the clerk first. One paragraph and one sample briefing from a past public packet.
6. Write the one page pilot agreement.
7. Write down the baseline questions you will ask the clerk and members.
