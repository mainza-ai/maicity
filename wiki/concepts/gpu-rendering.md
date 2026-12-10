# GPU-first rendering — not a regular web app

**Tiered GPU rendering, semantics always in the DOM.** Never compromise
on GPU performance; scale with the best GPUs; survive the limits of
time by keeping the durable assets (shaders + scene data) portable
while hardware improves underneath.

## Tiers

1. **Flagship — WebGPU:** compute shaders (constellation physics,
   GPU culling), render bundles, post-processing/bloom. 500k–1M
   ambient particles at 60fps is the researched class of performance.
2. **WebGL2:** instanced/point sprites, capped counts — the live
   live application (24,000 shader particles, 1 draw call/frame, FPS readout).
3. **Calm:** Canvas2D/DOM for reduced-motion, low-end devices, print.
   Every GPU visual has a DOM twin — a11y/search never depend on a shader.

## Rules adopted from research

- No per-frame JS loops over visual objects; physics/culling on GPU.
- Record once, replay cheaply (bundles/instancing); **precompile
  pipelines at startup** (Impeller lesson: no shader-compile jank).
- Adaptive quality governor (FPS-driven particle counts/DPR/bloom);
  pause off-screen; battery/thermal budgets are requirements.
- Engine: **PixiJS v8** primary (auto-detect WebGPU→WebGL2→Canvas),
  raw WGSL escape hatch, Rive for crafted micro-motion, Three.js
  only for a future 3D bet. Sources: MDN WebGPU, Chrome large-scene
  guide, PixiJS/Impeller/Rive docs (see `docs/GPU.md`).

## Connections

- [frontier-visualization.md](frontier-visualization.md) — what gets painted
- [memory-systems.md](memory-systems.md) — the database side of performance
- [../entities/application.md](../entities/application.md) — particle sky + tier probe

## Sources

`docs/GPU.md` (research + architecture), `docs/STACK.md` §2 (engine decision).
