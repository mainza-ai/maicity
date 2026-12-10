# Memory & database performance: agentic memory meets the town's database

> Deep research, December 2026. Two memory problems, often confused:
> **(1) agent memory** — what the AI remembers about people and episodes;
> **(2) the town's database** — the canonical record every module reads
> and writes (plan.md's Ledger), operated cheaply on one small box for
> years. They share Postgres and retrieval tricks, but their ethics,
> retention, and failure modes differ completely. This doc designs both,
> with performance budgets and an evaluation gate — because the public
> benchmark wars in this space prove that *vendor numbers alone must
> never decide* (see §4).

## 1. Three memories, kept surgically separate

| Memory | Contents | Owner & consent | Retention |
|---|---|---|---|
| **Civic (institutional)** | Temporal facts from minutes, packets, votes, ordinances — *with validity windows* | The town record; public by default, classified per plan.md legal layer | Per records schedule + legal hold; superseded facts kept, marked superseded — never silently overwritten |
| **Personal (episodic)** | A resident's preferences & past assistant interactions ("evenings, Spanish, Elm St") | The resident; **explicit opt-in**, per-device or per-account, exportable, deletable, TTL'd | Short TTL by default; purged on request instantly; *never* populated from sensitive categories (belief, health — SPIRIT.md/HELP.md) |
| **Procedural (system)** | What the agents/hosts have learned: briefing style fixes, eval lessons, host playbooks | Versioned in git + reviewed by humans; the agent *proposes*, a person merges | Permanent, as code/docs history |

Conflating (1) and (2) is how a helpful assistant becomes a surveillance
feature. They live in different tables, different retention jobs, and
different consent surfaces — the application's memory panel (below)
demonstrates the consent mechanics on-device.

## 2. Agent-memory frameworks: what the research surfaced

Landscape (all actively maintained, 2026):

- **Mem0** — extraction-first memory layer: distills conversations
  into stored facts, hybrid semantic+keyword+graph retrieval.
  Vendor-reported ~91–92% on LOCOMO (April 2026, their config);
  independent replications score materially lower (see §4).
- **Zep / Graphiti** — *temporal knowledge graphs*: every fact carries
  a validity window (`valid_at` → `invalid_at` when superseded),
  traced back to raw **episodes**. This is the model closest to civic
  memory: "library closed at 5" was true, then "closes at 8" became
  true, and a good answer cites *when each was true and what changed it*.
  Graphiti is open-source and DB-pluggable (Neo4j/FalkorDB/Kuzu-class
  graph stores).
- **Letta (MemGPT)** — OS-inspired tiered memory (core/archival) with
  self-editing agents; strong in several independent comparisons,
  heavier-weight to operate.
- **LangMem** (LangChain) — the *taxonomy* made concrete: **semantic**
  (facts), **episodic** (experience narratives), **procedural**
  (learned instructions), with hot-path tools + background extraction.
  Storage-agnostic — fits our three-memory split (§1) conceptually.
- **Cognee / Memobase / Supermemory / EverMemOS** — emerging; watch,
  don't bet the town on them this year.

**Recommendation:** adopt the *patterns*, spike two implementations.

1. **Civic memory → Graphiti-style temporal facts**, initially as a
   Postgres projection (temporal tables: fact, valid_from, valid_to,
   superseded_by, episode/citation pointer). Add a real graph store
   (FalkorDB/Kuzu-class, embedded-friendly first) **only if** the
   town eval (§4) shows multi-hop temporal questions failing on the
   Postgres projection.
2. **Personal memory → Mem0-vs-LangMem spike** in Phase 2, behind the
   opt-in/TTL/delete contract of §1. Default store for Mode-A/B
   deployments stays *inside the town's own Postgres* (no external
   memory SaaS holding resident facts by default — sovereignty).
3. **Procedural memory → repo-native** (prompts/playbooks in git,
   reviewed PRs). No framework needed; this is culture, not code.

## 3. The town database: management & performance stack

Postgres (FOUNDATION) remains canonical. Frontier here means
*operated* like a frontier team, on a $5–10 VPS:

- **Connection pooling from day one:** PgBouncer in **transaction
  pooling mode** (the 90% case) — thousands of client connections
  multiplexed onto ~25–50 server connections; size app pools ×
  instances explicitly, never unbounded.
- **Find the slow queries, always:** `pg_stat_statements` enabled
  permanently, reviewed ordered by `total_exec_time`; `auto_explain`
  for slow plans; dashboards (pgHero-class) in the admin surface.
  Performance work without this data is astrology.
- **Retrieval indexes that match the questions:**
  - Full-text: `tsvector` + GIN (works today, zero new systems).
  - Vector: **pgvector HNSW** (tune `m`/`ef_search` on the eval set;
    partial index per deployment is free — one town per instance).
  - Hybrid BM25+vector with reciprocal-rank fusion; cross-encoder
    rerank only if eval gains justify its latency/cost.
- **Sizing honesty (why pgvector first):** a 25-year archive ≈
  25 × ~40 packets × ~200 pp × ~4 chunks ≈ **800k chunks worst case**,
  realistically far less — comfortably inside pgvector's practical
  envelope on one box, with the *civic* fact graph (§2) orders of
  magnitude smaller. Dedicated vector DBs (Qdrant class: strong
  payload filtering, excellent standalone throughput in 2026
  benchmarks) and embedded LanceDB enter only when measured recall@k
  or p95 latency on *our* eval misses budget (§4) — never on a
  benchmark blog's numbers.
- **Write path integrity:** append-only audit/event tables, monthly
  range partitioning + retention/archival to object storage, hash-
  chained audit (tamper-evidence for minutes/votes is worth an
  afternoon), legal-hold flags that pin rows against retention jobs.
- **Migrations & schema ops:** Alembic (Python-side, matches FastAPI)
  with expand/contract discipline; ElectricSQL Shapes (§4 of
  STACK.md) keep client reads partial and fast as tables grow.
- **Backups that survive time:** WAL archiving + PITR (WAL-G or
  pgBackRest class), encrypted, *restore-drill tested quarterly* —
  plan.md already demands a tested restore; this is its mechanism.
  Hosted-mode option: managed Postgres with branching (Neon-class)
  for preview environments; self-hosted remains the sovereignty default.
- **Cache last:** materialized views and HTTP/Electric shapes first;
  Redis/Valkey only for a *measured* hot path (presence/ephemeral),
  each with a named owner and eviction story.

**Performance budgets (release gates, not aspirations):** packet
briefing citation-retrieval p95 < 300ms on the reference VPS; temporal
fact query p95 < 100ms; Decision Memory search p95 < 250ms; PgBouncer
server connections ≤ 50 under load test; zero full-table-seq-scan
queries in the top-20 by total time reviewed monthly.

## 4. Evaluation is the arbiter (the benchmark wars, warned)

Public agent-memory benchmarks are actively disputed: Mem0 reports
~91.6% LOCOMO vs Zep's ~80–83% in the same breath that Zep's own
historical claims (~84%) were scored ~58% in Mem0's replication
alleging methodology errors; independent harnesses (MemJudge,
agent-memory-bench) land all systems far lower (37–50% range on
*their* retrieval-graded tasks). Conclusion: **nobody's headline
number transfers to council packets.** Our gates, built Phase 1:

- **Town eval set** (plan.md trust rule 5): 15–20 real public packets,
  hand-checked questions incl. *temporal* ones ("When did library
  hours change, and why?"), citation-exactness scoring, clerk spot
  checks. Model/framework changes must not regress it; scores publish
  in-repo.
- **Memory-specific metrics:** temporal correctness (right fact *for
  the asked date*), superseded-fact leakage (citing dead facts as
  current = critical failure), personal-memory precision (false
  memories preferred-over-nothing must read near zero).
- **System metrics:** budgets in §3, cost/briefing by deployment mode.

## 5. Privacy & retention law-of-the-land for memory

Extraction filters block sensitive categories (belief, health, minors'
data) from *ever* entering personal memory (SPIRIT.md/HELP.md);
external-model modes redact before egress (plan.md Modes A/B/C);
per-instance encryption keys; memory access itself audit-logged;
deletion = row-level purge + index rebuild note, verified by test.
A resident's memory is theirs: export JSON anytime fits the
no-lock-in principle exactly.

## 6. Roadmap

1. **Now (application):** temporal-fact scrubber ("what was true in
   2022?") + on-device personal-memory consent/forget controls.
2. **Phase 1:** Postgres FTS + pgvector hybrid on the eval set;
   PgBouncer + pg_stat_statements in the compose stack; temporal
   tables for civic facts; publish eval v1 scores.
3. **Phase 2:** Graphiti-style projection (graph store only if eval
   demands); personal-memory spike (Mem0 vs LangMem) behind §1
   contract; partitioning/retention jobs with legal review.
4. **Phase 3 (measured, not assumed):** dedicated vector store,
   cross-encoder rerank, managed-Postgres branching for hosted mode —
   each behind the §4 eval gate.

## 7. Sources

- Mem0 vs Zep (vendor comparison + disputed LOCOMO numbers) — https://mem0.ai/library/agent-memory/zep-vs-mem0-which-ai-memory-layer-should-you-choose
- Graphiti (temporal knowledge graphs) — https://github.com/getzep/graphiti ; getzep.com/blog/graphiti-knowledge-graphs-for-agents
- Independent agent-memory benchmark — https://github.com/hamza-dev-tech/agent-memory-bench ; recalld.ai/benchmarks
- LangMem concepts (semantic/episodic/procedural) — https://langchain-ai.github.io/langmem/concepts/conceptual_guide
- Vector DB comparisons (directional) — https://encore.dev/articles/best-vector-databases ; arxiv.org/html/2608.12812 (empirical eval of 7 systems)
- PgBouncer transaction pooling + pg_stat_statements practice — https://johal.in/step-by-step-tutorial-optimizing-postgres-17-performance-pg_stat_statements-and-pgbouncer-1.22
- ElectricSQL Sync (Shapes) — https://electric-sql.com/docs/sync

## 8. Lacuna addendum (primary-source papers, Dec 2026)

Found via the Lacuna research graph; these sharpen §§2–4:

- **LoCoMo** (Maharana et al., ACL 2024; arXiv:2402.17753) — the benchmark
  itself: distilled **observations beat raw conversation logs** for recall
  (+~5% F1), **temporal reasoning is the hardest category**, and long-context
  models fall into an adversarial "hallucination trap" (up to 83% drop).
  → Validates our design: civic memory stores *observations with validity
  windows* (temporal facts), never raw dumps, and the town eval must include
  adversarial/temporal questions. Lacuna: https://lacuna.tiptreesystems.com/work/evaluating-very-long-term-conversational-memory-of-llm
- **Mem0** (Chhikara et al., arXiv:2504.19413) — extraction + update ops
  (**ADD / UPDATE / DELETE / NOOP**) over a managed fact store; selective
  retrieval claimed −91% p95 latency, −90% tokens vs full-context on their
  setup. → Adopted as our *interface contract* for personal memory
  (ops are auditable and deletable by construction), numbers treated as
  vendor-side until our §4 eval reproduces directionally.
  Lacuna: https://lacuna.tiptreesystems.com/work/mem0-building-production-ready-ai-agents-with-scalable/version/art_5b48b75e0c7d4318b2d426b9beb825ed
- **Efficient Personalization of Generative User Interfaces**
  (Peng et al., arXiv:2604.09876) — professional designers agree on "good
  UI" at only Cohen's κ=0.25; taste is learned sample-efficiently via
  **adaptive pairwise onboarding + mixture-of-archetypes reranking**
  (60.35% online win rate vs 41.25% zero-shot), while few-shot prompting a
  large model with examples *degraded* results ("context rot").
  → Adopted in the application as 3-choice taste onboarding (device-only,
  forgettable); in the product: preference *profiles* as structured
  mixtures, never example-dumps into prompts.
  Lacuna: https://lacuna.tiptreesystems.com/work/efficient-personalization-of-generative-user-interfaces
