# Tech stack: deep research & recommendation

> Online research, December 2026 (sources inline, §8). This supersedes
> the "proposed stack" sketch in FOUNDATION.md where they conflict; the
> *constraints* there still bind: boring where possible, one-command
> Docker Compose on a small VPS, AI optional/local-capable, WCAG 2.2 AA,
> one city = one deployment. The frontier additions (GPU-first visuals,
> local-first feel, realtime presence) must serve those constraints,
> not override them.

## 0. Recommendation at a glance

| Layer | Choice (default) | Why, in one line |
|---|---|---|
| App shell | **Next.js (React) PWA**, GPU canvas as an imperative island — **mobile-first** (phone portrait canonical, bottom thumb-nav; docs/MOBILE.md) | Team experience + ecosystem; DOM semantics/a11y/print are the product's durability; most residents' primary computer is a phone |
| GPU rendering | **PixiJS v8** (WebGPU→WebGL2→Canvas auto-detect) + raw WebGPU/WGSL compute escape hatch | One codebase, three tiers; bundles + ParticleContainer + compute (§2) |
| Micro-motion vectors | **Rive** where crafted UI motion earns it | GPU triangle-patch renderer, every platform |
| 3D (later bet only) | Three.js WebGPU renderer | Only when decision nebulae are approved — not before |
| Packaging | **PWA now**; Tauri later for a desktop chamber app | One codebase; native shell when a use case pays for it |
| Canonical data | **PostgreSQL** (+ pgvector when eval proves it) | FOUNDATION principle: one backup story, full-text now |
| Local-first sync | **ElectricSQL** (read-path Shapes; writes via our API) — spike vs PowerSync | Postgres-native, self-hostable, HTTP sync (§4) |
| Backend | **FastAPI modular monolith** (Python: AI/Docling gravity) | Workload is document/AI-bound, not req/s-bound |
| Realtime | WebSockets; self-hosted first, Durable Objects only for hosted mode | One-city-one-deployment sovereignty |
| AI ingestion | **Docling** pipelines (parse/tables/OCR/provenance) + model adapters | Page-level provenance is plan.md's hardest problem |
| Auth | Passkeys/WebAuthn + sessions, OIDC hooks, role model in Postgres | Boring, auditable, no password-reset sent to a vendor |
| Infra | Docker Compose + Caddy (TLS) + S3-compatible storage (MinIO self-host) | $5–10/mo honesty, encrypted backups, tested restore |
| Quality | TS strict · Vitest · Playwright (incl. GPU-tier + semantics tests) · pytest/ruff · OpenTelemetry | The GPU canvas is decorative-adjacent; semantics tests are the contract |

## 1. App shell: why Next.js, and what would change our mind

The shell's job is everything *except* the GPU sky: accessible DOM
semantics, SEO/print/public portal, forms, i18n, auth flows. Candidates:

- **Next.js** — largest ecosystem, React's hiring/volunteer pool
  (FOUNDATION: matches the founder's stack), mature PWA/server patterns.
  Costs reported in 2026 comparisons: heavier bundles and conceptual
  complexity (Server Components/caching) vs SvelteKit.
- **SvelteKit** — community benchmarks (vendor/blog-sourced, treat as
  directional) claim ~30–50% smaller bundles and higher req/s, plus
  top-rated DX. A real contender *if* low-end-phone TTI becomes the
  binding constraint — but it bets against the team's existing React
  fluency and the Pixi/React ecosystem gravity.
- Nuxt/Astro/Remix: fine frameworks, no decisive edge for this product.

**Decision:** Next.js, with GPU canvases mounted as imperative islands
(Pixi owns its canvas; React owns everything around it — no React
re-render in the frame loop, ever). **Revisit trigger:** Phase-1 spike
on a $150-class Android shows shell TTI/bundle failing the
"arrive" feeling (RELATIONSHIPS §4) — then SvelteKit gets its spike.

## 2. GPU rendering: PixiJS primary, raw WebGPU escape hatch

From our GPU research (docs/GPU.md, Chrome's large-scene guide):
render bundles + compute/indirect draws are the WebGPU wins; PixiJS v8
ships `WebGPURenderer` (fastest) → `WebGLRenderer` → Canvas via
`autoDetectRenderer`, plus a high-performance `ParticleContainer` and
access to the underlying WebGPU device for custom WGSL compute.
Three.js (WebGPU renderer, BundleGroup) is the credible *3D* option —
genuine depth vs Pixi's flat high-count scenes — but 3D is a later,
separate bet (decision nebulae), not the default.

**Decision:** PixiJS v8 for the constellation/aurora/first GPU
surfaces; raw WebGPU compute shaders written by us only where Pixi
doesn't reach (constellation physics/culling kernels); Rive for
crafted vector micro-motion if/when a surface earns it. **Spike
(Phase 1, 2 weeks):** identical constellation in Pixi-WebGPU,
Pixi-WebGL2, and raw-canvas2D on three machines (flagship laptop,
integrated GPU, mid phone) — frame-time table decides tier budgets.

## 3. Packaging: PWA now, native shells on evidence

- **PWA first:** one codebase, installable, offline-capable with the
  calm tier; served from the council's own box (sovereignty, §5 of
  RELATIONSHIPS). GPU access in browsers is real (WebGL2 everywhere,
  WebGPU growing) — enough for tiers 1–3.
- **Tauri later** if a desktop/chamber app earns it: Rust shell,
  system webview, small footprint and permission-scoping wins in
  2026 comparisons; Electron wins maturity/Chromium consistency at
  ~3–5× the footprint. Neither is needed to prove the wedge.
- **Flutter deferred, honestly:** Impeller (Metal/Vulkan, precompiled
  shaders) is arguably the best GPU UI story on mobile — but Flutter
  web still renders via Skia today, and a Dart rewrite of shell +
  semantics would burn the wedge budget. Revisit only if an
  app-store-native requirement appears with funding attached.
- Watchlist: GPUI (Rust, GPU-native UI) — promising, too early to bet
  a civic product on it.

## 4. Data & sync: Postgres canonical, ElectricSQL default, PowerSync the challenger

Local-first matters here: council offices have bad wifi, meeting
rooms have dead zones, and "the app works offline" is a trust feature.

- **ElectricSQL** (official docs read): a *read-path* sync engine —
  Postgres → clients over HTTP via typed **Shapes** (partial
  replication), writes go back through your own API. That shape fits
  us perfectly: writes stay API-mediated (audit log, roles, validation
  — plan.md's legal guardrails), reads get fast local-first fan-out.
  Self-hostable, Apache-2.0 server, Next.js/React integrations.
  — https://electric-sql.com/docs/sync
- **PowerSync** (the credible challenger): syncs into on-device
  SQLite with first-class *offline writes* (client-side queueing),
  multi-database support (Postgres/Mongo/MySQL…). If Phase-1 field
  tests show write-queueing (not just read speed) is the binding
  constraint — e.g. clerk capture on dead wifi — PowerSync wins that
  spike. Its own "Electric vs PowerSync" posts will of course favour
  PowerSync; weigh accordingly.
- **CRDTs (Yjs/Automerge):** only for genuinely collaborative text
  (co-drafted minutes/ordinances), later. Records that are *events*
  (votes, answers) don't need CRDTs; they need an audit log.

**Decision:** ElectricSQL default; PowerSync spike in Phase 1 with
pre-registered criteria (offline-write scenario, conflict UX, $5-VPS
footprint, self-host ops). Postgres + full-text search first;
pgvector only when the Packet Copilot eval shows semantic search helps
(plan.md already gates this).

## 5. Backend & realtime: FastAPI monolith, extract on evidence

Benchmarks in 2026 consistently place Axum (Rust) and Go several×
ahead of FastAPI on raw req/s and memory (single-core API tests:
~10⁵ vs ~10⁴ class numbers, framework-dependent). We accept that
trade deliberately: **our workload is document- and AI-bound** (PDF
ingestion, OCR, embeddings, model calls), where Python is the gravity
well (Docling, the entire ML ecosystem) and request latency is
dominated by model time, not framework overhead. FastAPI + Pydantic
v2 + orjson-style serialization keeps the monolith fast to build and
simple to run on one small box — the $5-VPS constraint.

**Realtime:** WebSockets for presence/live-meeting. Self-hosted
(in-process or a small dedicated service) is the default for
sovereignty; **Cloudflare Durable Objects** (hibernating WebSockets,
per-room coordination) are the hosted-mode convenience — only where
the council has *chosen* that data residency (plan.md deployment modes).

**Extraction triggers** (pre-agreed, so this isn't religion): if the
realtime gateway saturates a core, or API p95 misses budget *after*
profiling shows framework (not DB/model) in the hot path → extract
that one component to Go or Rust/Axum behind the same API contract.

## 6. AI ingestion: Docling-shaped, provenance-first

plan.md names ingestion the hardest engineering problem. **Docling**
(IBM, open source) is the current best-shaped tool: PDF/Office/HTML →
structured document with layout, tables, reading order, OCR for
scans, and page-level provenance — exactly the "cite the exact page"
contract Packet Copilot needs. Pipeline: Docling parse → chunk with
provenance → Postgres FTS (+pgvector later) → model adapters in the
council's chosen mode (hosted key / local / none). OCR backend stays
swappable (Docling's own seam) because scanned packets vary by city.

## 7. Cross-cutting: security, quality, ops

- **Auth:** passkeys/WebAuthn + server sessions; OIDC hooks for cities
  that have IdP; Postgres-backed roles (member/clerk/staff/attorney/
  public) + append-only audit log (plan.md). No belief data, ever
  (SPIRIT.md) — schema reviews enforce it.
- **Quality gates:** TypeScript strict; Vitest units; Playwright
  end-to-end *including* semantics tests asserting every GPU canvas
  has its DOM twin and T3 calm mode passes the flows; Python pytest/
  ruff; GitHub Actions CI (already running in this repo).
- **Observability:** OpenTelemetry traces + structured logs from day
  one; hosted mode may add error reporting, self-hosted stays local.
- **Ops:** Docker Compose (app, API, Postgres, Electric, object
  storage, Caddy) on the council's $5–10 VPS; scheduled encrypted
  backups with a *tested* restore (plan.md); dependency scanning in CI.

## 8. Sources

- MDN, WebGPU API — https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API
- Chrome, Rendering scenes with thousands of different objects — https://developer.chrome.com/docs/modern-web-guidance/guides/performance/large-scene-rendering
- PixiJS v8 launch + renderers guide — https://pixijs.com/blog/pixi-v8-launches ; https://pixijs.com/8.x/guides/components/renderers
- Flutter Impeller docs — https://docs.flutter.dev/perf/impeller
- Rive Renderer — https://rive.app/renderer ; https://rive.app/docs/runtimes/web/gpu-canvas
- ElectricSQL docs (Sync overview, Shapes, deployment) — https://electric-sql.com/docs/sync
- PowerSync vs Electric comparisons (weigh vendor bias) — https://powersync.com/blog/electricsql-electric-next-vs-powersync.md
- Next.js vs SvelteKit 2026 comparisons (directional, vendor-adjacent) — https://pkgpulse.com/guides/sveltekit-vs-nextjs-2026-full-stack-comparison ; https://beag.io/blog/nextjs-vs-sveltekit-saas-2026
- Backend benchmarks (directional) — https://levelup.gitconnected.com/i-built-one-api-in-rust-go-node-js-and-python-rust-did-116-000-req-s-on-one-core-fastapi-10-000-a2a3026a9774
- Desktop framework comparisons — https://pkgpulse.com/guides/best-desktop-app-frameworks-2026
- Cloudflare Durable Objects WebSockets — https://developers.cloudflare.com/durable-objects/best-practices/websockets
- Docling — https://docling.ai ; https://github.com/docling-project/docling

## 9. What we are explicitly not doing (yet)

No Flutter/Dart rewrite, no Rust/Go backend rewrite, no Three.js
everywhere, no CRDT-everything, no Kubernetes/microservices. Each has
a named revisit trigger above. Frontier where it counts (GPU
rendering, local-first sync, generative visuals); boring where it
must be (shell, auth, backups) — FOUNDATION.md's "boring technology,
exciting product," now with receipts.
