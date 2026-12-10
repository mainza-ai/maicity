# Memory systems — three memories, one town database, frontier-operated

## The three memories (kept surgically separate)

1. **Civic/institutional** — temporal facts from minutes/packets/votes
   with *validity windows* (Graphiti-style bi-temporal model): a fact
   is true *from* a date, superseded at another, always traceable to
   its episode/citation. Superseded is marked, never overwritten.
2. **Personal/episodic** — a resident's preferences/past interactions:
   explicit opt-in, TTL, export/delete, on-device option, never
   populated from sensitive categories (belief, health, minors).
3. **Procedural** — learned prompts, eval lessons, host playbooks,
   versioned in git and human-reviewed. The agent proposes; a person merges.

## The benchmark-war lesson

Mem0/Zep/Letta/LangMem headline LOCOMO numbers are **disputed across
methodologies** (vendor replication vs vendor claims vs independent
harnesses landing far lower). Nobody's number transfers to council
packets. **Our town eval set is the arbiter**: temporal questions,
citation exactness, superseded-fact leakage = critical failure,
published in-repo per release.

## Database performance stack

- **PgBouncer** transaction pooling (thousands of clients → ~25–50
  server connections); `pg_stat_statements` always on, reviewed by
  total time.
- **Retrieval:** FTS GIN now + **pgvector HNSW** hybrid (RRF);
  sizing math (~800k chunks worst-case 25-yr archive) fits pgvector —
  Qdrant/LanceDB only on measured recall/latency misses.
- **Integrity:** append-only hash-chained audit, monthly partitioning,
  retention + legal-hold pins, WAL PITR with quarterly restore drills.
- **Cache last:** materialized views/Electric Shapes first; Redis only
  for a measured hot path.
- **Budgets (release gates):** citation retrieval p95 <300ms, temporal
  queries p95 <100ms — on the reference $5–10 VPS.

## In the application

Temporal scrubber ("What was true in 2022?" — library hours change,
levy changes, dock repairs become a promise) + on-device
personal-memory consent/forget controls (localStorage).

## Connections

- [trust-and-citation.md](trust-and-citation.md) — superseded facts are a trust issue
- [local-first-data.md](local-first-data.md) — sync layer under all three memories
- [../roadmap.md](../roadmap.md) — eval harness is Phase-1 gate zero

## Sources

`docs/MEMORY.md` (research + architecture), `docs/STACK.md` §4–5.
