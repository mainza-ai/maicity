# Build the town together: SimCity, but every block is real

> Amendment to LIVING.md, which it supersedes on framing: **we are not
> making a gaming app.** The simulation layer is a *mirror and teacher*;
> the product is villagers connecting, adding to, and helping in their
> actual town — and expanding its real capacity, block by block.
> Research: asset-based community development (ABCD), time banking,
> community fridges/tool libraries (sources §6).

## 1. The SimCity metaphor, corrected

SimCity's enduring insight isn't "game." It's: *a city is a system you
can see whole, and small placed things compound.* Adopted honestly:

- **You can see whole** — the map shows assets, requests, and gaps
  across the whole village at once (the constellation is this, alive).
- **Placed things compound** — a tool library, a fridge, a welcome
  roster, a bench: each is small; together they're capacity.
- **Expansion is the point** — the town's real capacity grows because
  residents *added* to it, and the app's job is to make adding easy,
  visible, and connective.

What we refuse from the metaphor: fictional money, god-mode powers,
disaster toys, and any mechanic where "building" is only pretend.
**Every build action in MaiCity corresponds to a real-world act** —
placing a pin means "I will host/keep this here," claiming a request
means "I will show up for this," offering a skill means a neighbor
can actually call on it. The visualization is the town's true ledger
of generosity, drawn; the game-like feel is a side effect of seeing
your village grow.

## 2. The four real verbs (the whole builder UI)

1. **Add an asset** — "I can host a tool library shelf," "my porch
   fridge is open," "there's a quiet bench at…", "I host a little
   free library." Assets are *people-backed*; a named host owns upkeep.
2. **Post a need** — "Elm St needs sweeping help," "ride to the clinic
   Tuesday," "someone to translate this letter." Needs are first-class
   citizens on the map, not shameful tickets.
3. **Offer a skill/time** — the ABCD inventory: gifts, skills,
   languages, tools, spare hours. Time-banking logic (an hour offered
   is an hour banked in reciprocity — social, never purchasable).
4. **Show up & close the loop** — claim → do → confirm. The requester
   (or host) confirms; the map updates; the constellation thread
   between those two people lights permanently. *That* thread is the
   score that matters.

## 3. Town capacity — the expansion meter (real, not points)

Four capacities, each computed from verified, host-maintained
contributions (never from clicks alone):

- **Welcome** — active greeters/hosts, first-week check-ins staffed
- **Care** — requests claimed→confirmed, fridge/tool-library uptime,
  ride roster coverage
- **Knowledge** — little libraries, translation pool depth (languages
  covered), packet/budget explainers hosted
- **Commons** — shared assets maintained (benches, gardens, sheds),
  hours logged by crews

**Dark cells are the call to action.** A coverage map that honestly
shows "east Elm St: no welcome host, two open requests" is more
valuable than any score — it tells a SimCity-minded resident exactly
where their hour matters most (ABCD's map→connect→celebrate loop).

## 4. The living sim's new job

LIVING.md's Demo City agents remain — as *rehearsal and invitation*:
the practice town where a nervous newcomer practices hosting before doing
it for real, and where the map's feedback (brightness, pulses) trains
the eye. In a real deployment the mirror fills with *actual*
contributions (aggregate-anonymized where sensitive); the sim engine
becomes the town's live dashboard of its own generosity. Play teaches;
building counts.

## 5. Guardrails (unchanged, restated for builders)

Record stays sacred and separate (trust-and-citation) · assets are
host-verified before they count toward capacity (anti-gaming: a pin
with no human behind it is just a pin) · equity lens: coverage gaps
are shown, never hidden by averages · no purchasable capacity, no
leaderboards of people (celebrate *places'* growth, thank *people*
by name in person) · every contribution deletable by its owner.

## 6. Roadmap

1. **Now (application):** Build panel — tappable Demo City grid, asset
   palette, request cells, capacity bars that grow as you build/resolve,
   feed of contributions. Every click is a rehearsal of a real verb.
2. **Phase 1:** real asset/request/skill records in the town DB
   (ElectricSQL sync), host verification flow, coverage-gap map from
   the Ledger — Demo City seeds become the pilot town's map.
3. **Phase 2:** time-bank reciprocity ledger (social currency only),
   crew scheduling for commons upkeep, capacity trends in the
   morning-after recap ("Welcome capacity grew this week because…").
4. **Gate:** if residents use the map to *place* things but never to
   *show up*, the verbs are wrong — redesign with the clerk/hosts
   before adding features. Expansion must be real or it is decoration.

## 7. Sources

- Asset-Based Community Development (ABCD): map → connect → celebrate; assets over deficits — nurturedevelopment.org/asset-based-community-development ; imls.gov asset-mapping guide
- Time banking & mutual aid: timebanks.org ; community fridges/tool libraries as commons recipes — relationalbuilder.org/commons
- LIVING.md (simulation layer this amends), MEMORY.md (temporal facts underneath), SOCIAL.md (object graph: person→place/promise edges are exactly these build acts)
