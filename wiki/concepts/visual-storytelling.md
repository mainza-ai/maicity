# Visual storytelling — continuity is the frontier

From Lacuna's 2026 frontier (CANVAS, Narrative Weaver, PlotCraft):
long visual stories fail by **drift** — characters morph, rooms shift,
props resurrect. The winning architecture is explicit: a **director**
planning the whole story, **world-state anchors** (canonical traits per
person/place/prop), generation conditioned on anchors, and a **QA
judge** selecting/checking frames against targeted questions.
LLMs also hit a "reasoning wall" on free-form complex layouts —
templates + iterative refinement beat free generation (PlotCraft).

## MaiCity translation

- **Town Story player** (built): the week as 5 templated chapters,
  each with continuity anchors + a visible QA line ("Rosa consistent ·
  dock state correct for this year · citation present").
- **Decision Storyboards** (next): prop-state transitions over time
  (dock: wish → approved → built), judge-verified against temporal facts.
- **Parcel Lens stories / newcomer film / meeting-night cinema**:
  same director+anchors+judge pattern, surfaces ranked in source doc.
- **Guardrails:** every frame resolves to person/place/promise ·
  generated imagery labeled · no synthetic likenesses of real
  residents · full text equivalent · reduced-motion = manual advance ·
  a frame failing QA ships as text + anchor, never plausible wrongness.

## Connections

- [frontier-visualization.md](frontier-visualization.md) — the surfaces these stories play on
- [memory-systems.md](memory-systems.md) — temporal facts are the world-state
- [trust-and-citation.md](trust-and-citation.md) — QA judge ≈ cite-or-silence for frames

## Sources

`docs/STORYTELLING.md` (Lacuna: CANVAS arXiv:2604.13452, Narrative Weaver CVPR 2026, PlotCraft ICML 2026).
