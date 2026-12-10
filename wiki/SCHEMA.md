# Wiki schema — how agents maintain this wiki

> Adapted from Karpathy's *LLM Wiki* pattern (gist `442a6bf…`):
> the wiki is a persistent, compounding artifact between us and the raw
> sources. Knowledge is compiled once and kept current — never
> re-derived from scratch each session. **The LLM writes the wiki;
> humans curate sources, ask questions, and decide.**

## 1. The three layers

| Layer | Location | Mutability |
|---|---|---|
| **Raw sources** | Repo root `*.md` (README, FOUNDATION, plan), `docs/*.md` research briefs, `app/`, git history, and the external research URLs cited inside those docs | Append/correct like normal project docs, but do not rewrite history silently; the wiki synthesizes *from* them |
| **The wiki** | `wiki/` (this directory) | LLM-owned. Create, update, cross-link freely — this is the layer that must stay consistent |
| **The schema** | This file + root `AGENTS.md` (pointer) | Co-evolved deliberately; changes here are decisions, note them in `wiki/log.md` |

## 2. Structure & conventions

```
wiki/
  SCHEMA.md        this file — how to maintain the wiki
  index.md         content catalog (read this FIRST when answering)
  log.md           chronological append-only record (§5 format)
  overview.md      the synthesis in one page
  roadmap.md       phases, gates, spikes, open decisions
  sources.md       every raw source, repo docs + external research
  concepts/        idea pages (relationships-first, gpu-rendering, …)
  entities/        people-roles, places, artifacts (personas, MaiCity, application)
```

- **Links:** relative markdown links (`[text](concepts/gpu-rendering.md)`)
  — they work on GitHub *and* in Obsidian's graph view. One link per
  concept mention is enough; don't link-spam.
- **Page shape:** `# Title` → one-line summary → the essentials →
  `## Connections` (related pages) → `## Sources` (raw docs/URLs).
  Keep pages skimmable; depth lives in linked source docs.
- **Language discipline (production mindset, 2026-12-12):** never call
  this application a `prototype`, a `mock`, or a `demo`. It is a real
  application for real people, production-directed from day one —
  throwaway-trial vocabulary invites throwaway engineering. The former
  two-word town name is retired for branding (2026-12-12): **the town
  is MaiCity** — every deployment is a MaiCity town, and the example
  town in the application is MaiCity too. (The rehearsal sim is a
  practice mirror by *function*, never by brand.)
  Likewise avoid prose `placeholder` for anything shipped. Enforced by
  `scripts/wiki_lint.py` check 5 (this file, AGENTS.md, and the
  historical `log.md` are exempt — the log records what was said then).
- **Temporality:** claims have validity windows in this project
  (see concepts/memory-systems). When a source supersedes an older
  claim, update the wiki page *and* note the supersession — never
  silently rewrite what the wiki previously said across history.
- **Unknowns are content:** mark open decisions and data gaps as
  `` — a lint pass turns them into research questions.

## 3. Operations

### Ingest (new source arrives)
1. Read the source. 2. Update/create affected wiki pages (a source
usually touches 3–10). 3. Update `index.md` summaries. 4. Append one
`log.md` line (§5). 5. If the source changes a *decision*, also update
`roadmap.md` open-decisions.

### Query (answering from the wiki)
Read `index.md` first, drill into pages, synthesize with citations to
wiki pages *and* their raw sources. **File valuable answers back**:
a comparison or synthesis asked in chat becomes a wiki page + log line.

### Lint (health check — script + agent judgment)
Run `python3 scripts/wiki_lint.py` (links resolve, index coverage,
log format, orphan pages), then agent-review: contradictions,
stale-vs-superseded claims, concepts mentioned without pages,
missing cross-references, research gaps. Log the pass.

## 4. Current synthesis (read before answering anything)

People first (relationships, hospitality, serendipity) over schemas;
one shared town memory underneath; frontier GPU/generative visuals;
help and spirituality as first-class, carefully-gated layers; decided
in spikes on our own measurements, never vendor numbers. Start at
[overview.md](overview.md).

## 5. Log format (parseable)

Append-only, newest at the bottom:

```
## [YYYY-MM-DD] <type> | <Title>
```

Types: `ingest`, `query`, `lint`, `decision`, `create`. One line of
detail under each heading. Never edit past entries — supersede with a
new one. Verify habits: `grep "^## \[" wiki/log.md | tail -5`.
