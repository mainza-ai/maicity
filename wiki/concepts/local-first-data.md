# Local-first data — Postgres canonical, synced to every door

One town, one deployment, one Postgres — served to every client
local-first via sync, so dead wifi in the meeting room never loses a
motion. **Writes stay API-mediated** (audit log, roles, validation);
reads fan out fast and partial.

## Decisions (researched Dec 2026, spikes pre-registered)

- **ElectricSQL (default):** read-path sync engine — Postgres →
  clients over HTTP via typed **Shapes** (partial replication),
  self-hostable, Apache-2.0 server. Fits our write-mediation needs.
- **PowerSync (challenger):** on-device SQLite with first-class
  offline *writes*. Wins the spike if clerk capture on dead wifi —
  not read speed — is the binding constraint.
- Spike criteria: offline-write scenario · conflict UX · footprint on
  the reference $5 VPS · self-host ops burden. Decided on evidence.
- **CRDTs (Yjs/Automerge) only later**, for genuinely collaborative
  text (co-drafted minutes). Event records (votes, answers) need an
  audit log, not CRDTs.

## Stack context

FastAPI modular monolith (Python = AI/Docling gravity; Go/Rust
extraction triggers pre-agreed), Docling ingestion with page
provenance, pgvector when eval proves semantic search helps,
passkeys/OIDC auth, Docker Compose + Caddy + MinIO, OTel.

## Connections

- [memory-systems.md](memory-systems.md) — what syncs, and how it's retained
- [gpu-rendering.md](gpu-rendering.md) — rendering tiers above this data layer
- [../roadmap.md](../roadmap.md) — Phase 1/2 adoption order

## Sources

`docs/STACK.md` §§4–7 (ElectricSQL official docs fetched; PowerSync comparisons weighed for vendor bias).
