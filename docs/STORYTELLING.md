# Visual storytelling: the frontier, researched on Lacuna

> Deep research via Lacuna (Dec 2026): three searches (visual storytelling
> & multimodal narrative; interactive data storytelling; generative visual
> story creation) + three papers read in context. Built proof:
> the **Town Story** player in `app/index.html`.

## 1. What the latest research actually says

**Continuity is the hard problem — now solved architecturally, not by bigger models.**

- **CANVAS** (arXiv:2604.13452, 2026) — training-free multi-agent
  storyboarding that treats narrative as *world-state modeling*: a
  global continuity plan up front (character states per shot, location
  clusters, object transitions), generation conditioned on **visual
  anchors** from persistent memory, and a **QA judge** that picks the
  best of N=3 candidate frames against targeted questions ("correct
  jacket? artifact missing as planned?"). Results: background
  continuity +21.6%, human preference 68.3% over the strongest baseline.
  Key insight: *explicit* world-state beats implicit attention over
  previous frames — drift is a modeling failure, not a resolution failure.
- **Narrative Weaver** (CVPR 2026) — MLLM "director" plans the story and
  emits frames interleaved with text; a diffusion "animator" renders
  from a **geometric-decay memory bank** (older frames compress, cost
  goes quadratic→linear). Deliberately balances consistency vs dynamics
  (avoiding the static "copy-paste" trap) and autonomously uses cinematic
  techniques — cut-ins for detail, cross-cuts for parallel action.
  User preference 45.3% vs 28.0% / 21.5% for strong editors.
- **PlotCraft** (ICML 2026) — LLMs fail at complex multi-panel
  visualization layouts (overlaps, ignored instructions): there's a
  "reasoning wall" — hard-task performance stays flat under ~100B
  parameters, and SFT on examples barely helps hard tasks. What works:
  multi-turn refinement against judge ensembles (κ≈0.88 with humans).
  → Product implication: **constrained templates + iterative refinement**,
  never free-form LLM layout for anything a resident must read accurately.

Adjacent signals from the same searches: streaming multi-shot generation
for interactive storytelling (ShotStream), cinematic narrative benchmarks
(MuSS), narrative-grounded attention in 3D story worlds — the field is
converging on *director + memory + judge* architectures.

## 2. The MaiCity translation: Town Story director pattern

```
Ledger temporal facts ──► Story Director (LLM, per LLM.md settings)
   (world-state: who/where/what-changed, valid-as-of dates)
        │
        ├─► Continuity plan: chapters = council loop stages,
        │   anchors per place/person/promise (canonical traits in DB)
        ├─► Frame renderer: templates + GPU surfaces (constellation,
        │   map, particle sky) — never free-form layout (PlotCraft)
        └─► QA Judge (eval gate): per frame — Is Rosa the same Rosa?
            Is the dock present/absent per *this year's* facts?
            Does every claim cite its packet page?
            FAIL → regenerate / fall back to text frame
```

Rules carried over from FRONTIER.md + trust rules: every frame resolves
to a real person/place/promise; generated imagery is labeled as such;
**no synthetic likenesses of real residents** (abstract anchors/icons,
consented photos only); every frame carries its as-of date so temporal
continuity is checkable; full text equivalent per frame; reduced-motion
= manual advance only.

## 3. Surfaces (ranked by research-fit ÷ cost)

1. **Town Story** *(built)* — the week as a 5-chapter visual narrative
   (Prepare→Meet→Decide→Follow→Report) with continuity anchors per
   chapter and a QA checklist line. Player: prev/next, dots, autoplay.
2. **Decision Storyboards** — contested decisions as multi-frame
   narratives with prop-state transitions (the dock: wish → approved →
   built), judge-verified against temporal facts.
3. **Parcel Lens stories** — tap a parcel: zoning/permits/history as a
   visual timeline on the real map (MAPS.md).
4. **Newcomer film** — personalized first-week story (taste profile from
   Lacuna GenUI onboarding, LLM.md) — "your town, in five frames."
5. **Meeting-night cinema** — constellation cross-cuts during live
   votes (Narrative Weaver cinematography, chamber screen).

## 4. Roadmap

1. **Now:** Town Story player — templated chapters, anchor list, QA
   checklist surfaced in UI, passport stamp for completing the story.
2. **Phase 1:** world-state anchors in Postgres (canonical place/person/
   promise traits); director prompt in the engine settings; judge =
   town eval subset (MEMORY.md) run per generated story.
3. **Phase 2:** candidate generation + judge selection (N=3, flagship
   tier only — CANVAS's cost/quality sweet spot), streaming frames,
   voice narration from opted-in residents.
4. **Gate:** a frame that can't pass its QA checklist ships as text +
   anchor icon, never as plausible-looking wrongness. In a civic app,
   a beautiful lie is worse than an ugly truth.

## Sources (Lacuna)

- CANVAS: Continuity-Aware Narratives via Visual Agentic Storyboarding (arXiv:2604.13452) — lacuna.tiptreesystems.com/work/canvas-continuity-aware-narratives-via-visual-agentic
- Narrative Weaver (CVPR 2026) — lacuna.tiptreesystems.com/work/narrative-weaver-towards-controllable-long-range-visual
- PlotCraft (ICML 2026) — lacuna.tiptreesystems.com/work/plotcraft-pushing-the-limits-of-llms-for-complex/version/art_b880688795f445f0a4e8d3853214be29
- ShotStream (arXiv:2603.25746), MuSS (arXiv:2604.23789) — via Lacuna search, titles/venues as indexed
