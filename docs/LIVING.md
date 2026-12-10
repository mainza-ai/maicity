# Gamification as a living simulation — Demo City, alive

> Research: Lacuna (Generative Agents, Park et al. 2023/UIST; AgentSociety;
> gamification-motivation surveys) + web (participatory-budgeting game
> cases: Helsinki OmaStadi, Óvar; self-determination theory). Application:
> the Living Town panel in `app/index.html` — a working tick-based
> simulation you can wake, tend, and watch react.

## 1. The idea: a simulated mirror of the town, not points on the record

Static apps die: nothing changes, nothing remembers you, the town
looks the same on day 40 as day 1. The fix is not badges sprinkled on
forms. It is a **living simulation** — a persistent little world whose
residents have routines, moods, energy, and relationships; where your
actions have visible consequences; where news travels person to
person; and where the "game" is simply *being a neighbor in a town
that breathes*.

Two worlds, kept surgically separate (the guardrail that makes the
whole thing safe):

- **The Official Record** — grave, cited, human-owned. Game mechanics
  never touch it: no points for votes, no scores on comments, nothing
  in the sim can alter a real agenda, minute, or decision.
- **The Living Mirror** — Demo City (and, in a real deployment, an
  opt-in, aggregate-only reflection fed by the town's public rhythms).
  Here everything is play: quests, seasons, emergent stories. It is
  always labeled as simulation. Its job is to teach, attract, and
  connect — then hand people, gently, to the real town.

## 2. What the research says

**Generative Agents (Park et al., UIST 2023 — via Lacuna).** 25 LLM agents
in a small-town sandbox ("Smallville"), each with a **memory stream**
(scored by recency/importance/relevance), **reflection** (periodic
higher-level insights), and **planning** (hierarchical daily plans).
Ablations show all three components matter for believability.
Emergent behavior from tiny seeds: one agent's party intent spread
invitations for two days until neighbors arrived together (52% of
town aware); candidacy awareness grew 4%→32% by "gossip." Human
raters judged the full architecture *more believable than
human-authored baselines* (TrueSkill μ≈29.9). Caveats the authors
flag, which we adopt as design constraints: **cost/latency at scale**,
hallucination/memory errors, politeness bias, and **parasocial/
deepfake-manipulation ethics**. Our adaptation: rule-based tick agents
first (cheap, deterministic, offline), LLM reflection as a later
nightly batch — Park's *architecture*, not his inference bill.
Lacuna: https://lacuna.tiptreesystems.com/work/generative-agents-interactive-simulacra-of-human-behavior/version/art_2ddf255d449548818025c7df5f2c0f99

**Scale patterns (AgentSociety et al., via Lacuna).** Large-scale
LLM-agent societies are now feasible research objects — but value/
misalignment propagates: rogue or skewed agent values shape *collective*
behavior. → Our agents are seeded archetypes with transparent,
inspectable rules; no hidden value mining, ever.

**Gamification science (SDT).** Self-determination theory is the
dominant explanatory frame: mechanics help when they feed **autonomy,
competence, relatedness**; salient controlling rewards *undermine*
intrinsic motivation (overjustification effect) — the exact failure
mode for civic duty. Our Passport therefore stamps *exploration and
contribution*, never positions, votes, or attendance quotas.

**Civic cases (web).** Helsinki's OmaStadi participatory budgeting
studied gamification deepening participation (Hanken research);
Óvar, Portugal reported ~25% turnout with gamified participatory
budgeting (leaderboards on *proposals* — a pattern we deliberately
adapt, not copy: celebrating *ideas'* support is safer than ranking
*people*, and even that stays in the sim layer); @Stake (NYC PB card
game) and Empaville (hybrid role-play PB sim) show games teaching
deliberation itself. Lesson: games work when they simulate the
*real civic loop* (propose→weigh→decide→follow through), not when
they bolt points onto forms.

## 3. The living loop (mechanics taxonomy)

Every existing surface gets a living counterpart — nothing static:

| Surface | Living mechanic |
|---|---|
| Five Doors | Each door is now a *role in the sim* with its own quests, energy, and arc |
| Constellation | Nodes brighten/dim with their agents' social energy; threads pulse when events fire |
| Mission Board | Missions spawn follow-up events (owner gets tired, neighbor helps, deadline drama) |
| Decision Memory | Sim reflections quote old decisions in new contexts ("Theo asked about 2022…") |
| Budget Seesaw | Seasonal Budget arc: assumptions season, clerk-checked, attaches to sim motions |
| Community Board | Questions get agent answers over time; duplicates visibly merge |
| Quiet Room / Welcome | Hospitality actions measurably raise belonging — and cost host energy |

**Core resources (visible, finite, kind):** hosts have *energy* —
kindness is budgeted, resting is a mechanic, burnout is a lose-state
the town must tend. That single resource makes hospitality strategic
without making it transactional.

**Emergent events:** seeded intentions propagate ("Rosa wants the
street sweeping answered" → Dev answers → 4 neighbors hear → mood
rises) — Park's party, civic edition. Deterministic seeded ticks
first; LLM reflection later, batched and reviewed.

**Seasons (real civic calendar, sim mirrors):** Budget Season ·
Welcome Week (newcomer quests) · Storm Week (help-routing drills) ·
Town Birthday. Seasons end; the town remembers (temporal memory, §d).

## 4. Anti-gaming guardrails (non-negotiable)

1. Sim discoveries never alter the Official Record; sim is labeled, always.
2. No rewards tied to votes, positions, attendance, or belief. Ever.
3. No loss-framed streaks; the town *waits* when you're away (no decay punishment).
4. Agents are archetypes, never deepfakes of real residents; sim "news" is never presented as real news.
5. Aggregate-only mirroring in real deployments; opt-in at the town level; personal data never feeds agents.
6. Manipulation audit: a named human reviews emergent behavior weekly (hosts), with a kill switch per season.

## 5. Success metrics (alive ≠ addictive)

Practice-to-real bridge rate (sim players who attend/help once for real) ·
first-time participant conversion · quests completed per door ·
belonging/harmony deltas in sim after interventions · *returning
because people miss people* (qualitative, clerk council). Time-in-app
is explicitly **not** a KPI.

## 6. Roadmap

1. **Now (application):** Living Town tick sim — 6 agents, mood/energy/social,
   emergent event feed, three interventions with energy costs, passport
   stamp #10 *Tend the town*. Fully client-side, seeded, offline.
2. **Phase 1:** persistent sim state (Electric/Postgres), seasonal arcs
   tied to the pilot's real calendar (sim only), constellation node
   brightness bound to agent state.
3. **Phase 2:** LLM reflection batch (nightly, reviewed), richer agent
   memory streams per MEMORY.md §1; participatory-budgeting season
   game with clerk-checked assumptions.
4. **Gate throughout:** if the sim ever confuses a resident about what
   is real, it fails and gets simplified until it can't.

## Sources

- Park et al., Generative Agents (UIST 2023) — Lacuna link in §2; arXiv:2304.03442
- AgentSociety (arXiv:2502.08691) — lacuna.tiptreesystems.com/work/agentsociety-large-scale-simulation-of-llm-driven-generative
- Gamification & motivation surveys (SDT; manipulation/data-protection) — lacuna.tiptreesystems.com/work/gamification-in-the-age-of-ai-surveying-player
- Helsinki OmaStadi gamified PB (Hanken) — hanken.fi/en/news/gamification-can-deepen-citizen-participation-public-budgeting-decisions
- Óvar participatory budgeting turnout — ansa-eap.net
- @Stake card game (NYC PB) — doi.org/10.1145/2818052.2869125
