# GPU-first rendering: research and recommendation

> Online research, December 2026. Question: how do we avoid building
> "just a regular web application" — DOM-bound, CPU-bound, aging badly —
> and instead build a GPU-intensive visual experience that runs best on
> the best GPUs and survives the limits of time?
> Sources are cited inline; key ones were read in full (MDN WebGPU API,
> Chrome's large-scene rendering guide, Flutter Impeller docs).

## TL;DR recommendation

**Tiered GPU rendering, with semantics always in the DOM:**

1. **Flagship tier — WebGPU** (compute shaders + render bundles +
   post-processing): the Living Constellation simulated and culled
   *on the GPU*, hundreds of thousands of ambient particles, bloom.
   Best GPUs → best experience, automatically, forever: the same scene
   just gets faster and richer as hardware improves.
2. **WebGL2 tier** (instancing, capped particle counts) — today's
   live application runs here (24,000 shader-animated particles).
3. **Calm tier** — Canvas2D/DOM, reduced motion, low-end phones,
   print. Always available, equally truthful.

The canvas is *never* the only source of truth: every GPU visual has a
DOM equivalent (lists, headings, buttons), so accessibility, search,
and screen readers never depend on a shader succeeding.

## Findings from the research

### 1. The DOM/regular-web ceiling is draw calls from JS, not the GPU

Chrome's large-scene rendering guide puts it precisely: issuing
thousands of per-object draw calls from JavaScript every frame keeps
the main thread busy "even when the GPU can easily draw the geometry."
WebGPU attacks exactly this with **render bundles** (record draws once,
replay with one call per frame) and **compute shaders + indirect
draws** (the GPU decides what to draw; JS stops looping over objects).
Its verdicts by case:

- Thousands of *static* different objects → render bundles win.
- Per-frame visibility changes (cities!) → GPU culling via compute.
- Per-frame-changing instances (particles, crowds) → compute shader
  updates a storage buffer; the draw reads it directly.
- Many copies of the *same* mesh → instancing ties in both APIs.

Source: Chrome, "Rendering scenes with thousands of different
objects" — https://developer.chrome.com/docs/modern-web-guidance/guides/performance/large-scene-rendering

### 2. WebGPU is the modern, maintained GPU path (WebGL is frozen)

MDN: WebGPU is "the successor to WebGL, providing better compatibility
with modern GPUs, support for general-purpose GPU computations, faster
operations, and access to more advanced GPU features" — aligned with
Metal/Vulkan/Direct3D 12, with first-class **compute-based particles,
post-processing (color, sharpening, depth-of-field), GPU culling**, and
cheaper per-object CPU cost. WebGL gets no new features (OpenGL is
frozen upstream). Caveat: MDN marks WebGPU "Limited availability"
(not Baseline yet) — hence the mandatory fallback tiers, not a reason
to avoid aiming at it.

Source: MDN WebGPU API — https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API

### 3. Engines already shipping this stack

- **PixiJS v8**: `WebGPURenderer` (fastest where available) →
  `WebGLRenderer` (WebGL2) → CanvasRenderer, with `autoDetectRenderer`;
  new `ParticleContainer` and GPU compute-shader physics are headline
  features. https://pixijs.com/blog/pixi-v8-launches
- **Rive Renderer**: vector UI/animation tessellated into triangle
  patches on "a massively parallel triangle rasterization pipeline
  [that] comes standard on desktop and mobile GPUs", with
  Metal/Vulkan/D3D11/D3D12/OpenGL-WebGL backends — the GPU-native
  answer for crafted 2D motion/UI. https://rive.app/renderer
- **Flutter Impeller** (the native-app lesson): precompiles *all*
  shaders and pipeline state at build time on Metal/Vulkan so there is
  **no shader-compilation jank at runtime** — "predictable performance"
  by construction. https://docs.flutter.dev/perf/impeller
  (Note: Flutter web still uses Skia today — engines lag platforms.)

### 4. Measured scale (why "best on best GPUs" is real)

Independent WebGPU compute-particle write-ups report the pattern
consistently: **500k–1M particles simulated on GPU at locked 60fps**
in a browser tab, versus tens of ms/frame for the equivalent JS loop —
roughly a 4×+ frame-rate class difference at 500k particles. Chrome's
guide adds the honest caveat: savings depend on scene/browser/device —
*measure, don't assume*. Our application therefore ships an FPS readout
(24k WebGL2 particles) so every machine reports its own truth.

## Architecture for MaiCity

```
┌─ Semantics (DOM, always) ────────────────┐   headings, buttons, lists,
│  screen-reader tree, search, print       │   help routes — zero GPU need
├─ Scene state (town graph) ───────────────┤   people/places/promises/
│  shared data, worker-updated             │   decisions — the only truth
├─ Render tiers (GPU, swappable) ──────────┤
│  T1 WebGPU: compute constellation physics │
│     + GPU culling + render bundles + bloom│
│  T2 WebGL2: instanced/point sprites,     │
│     capped counts (live application)       │
│  T3 Canvas2D/DOM calm: reduced motion,   │
│     low-end, projector-safe stills       │
└──────────────────────────────────────────┘
```

Rules learned from the research, adopted as law:

1. **No per-frame JS loops over visual objects.** Positions/physics/
   culling happen in compute shaders (T1) or vertex shaders (T2);
   JS only sends camera/uniforms and occasional state changes.
2. **Record once, replay cheaply.** Render bundles (T1) / instancing
   (T2) — the Impeller lesson: precompile pipelines at startup, never
   hitch on first-frame shader compilation.
3. **Adaptive quality governor.** Rolling FPS EMA steps particle
   count, bloom, and pixel ratio up/down. Flagship GPUs get the full
   sky; a five-year-old phone gets the calm tier — same town, same story.
4. **GPU canvas is decorative-adjacent.** `aria-hidden` where purely
   atmospheric; every meaningful visual has its DOM twin (the
   constellation ships its name-chips for exactly this reason).
5. **Pause off-screen, respect battery/thermals.** IntersectionObserver
   stops loops; idle screens dim particle counts. "Best on best GPUs"
   must never mean "hot on yours."
6. **Portability for longevity.** WGSL/GLSL shaders + plain scene data
   are the durable assets; engines (PixiJS vs raw WebGPU vs Three.js
   for the 3D nebulae bet) are swappable tiers around them. Hardware
   improves under a fixed shader budget forever — that's the
   "survive the limits of time" mechanism, not a slogan.

## Candidate stack (to spike in Phase 1, not decided-blind)

| Role | Candidate | Why |
|---|---|---|
| 2D GPU scene (constellation, aurora) | PixiJS v8 (WebGPU→WebGL2 auto) | Bundles + ParticleContainer + compute escape hatch |
| 3D decision nebulae (later bet) | Three.js WebGPU renderer | BundleGroup/indirect draws per Chrome guide |
| Crafted icon/motion micro-UI | Rive | GPU triangle-patch vector renderer, all platforms |
| Raw escape hatch | WebGPU/WGSL directly | Compute physics/culling beyond engine defaults |
| App shell/semantics | DOM (Next.js per FOUNDATION) | A11y, SEO, print — the unglamorous durability |

## Roadmap

1. **Now:** WebGL2 particle-sky in the application (24k shader
   particles + live FPS). The decision is demonstrated, not just argued.
2. **Phase 1 spike (2 weeks):** same constellation in PixiJS v8 —
   WebGPU vs WebGL2 frame-time table on ≥3 machines (flagship laptop,
   integrated GPU, phone). Pick the tier-1 engine on evidence.
3. **Phase 2:** compute-shader constellation (physics + culling on GPU,
   100k ambient motes, bloom pass), adaptive governor, Meeting Mode
   projected-size validation.
4. **Never:** GPU-only text/semantics, per-frame JS object loops,
   shader compilation on the interaction path.

## Risks (stated plainly)

- WebGPU availability is still "Limited" (MDN) — Safari/Firefox lag
  means T2/T3 are load-bearing, not legacy charity.
- Thermal/battery on phones: uncapped particles cook devices; the
  governor and off-screen pause are requirements, devices are the
  five-dollar-VPS town's real phones.
- Complexity budget: a GPU pipeline is a second codebase to debug
  (async validation errors, device loss). Mitigated by engine-first
  (PixiJS) and the DOM-twin rule — if the GPU layer dies, the town
  still works.
