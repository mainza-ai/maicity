# MaiCity — agent notes

**Read `wiki/SCHEMA.md` and `wiki/index.md` before doing anything else.**
This repo maintains an LLM-compiled wiki (Karpathy pattern) in `wiki/`:
the wiki is the synthesis; root docs and `docs/*.md` are raw sources.
When you learn/decide/research something durable: update the affected
wiki pages, refresh `wiki/index.md`, append a `wiki/log.md` line
(`## [YYYY-MM-DD] <type> | <Title>`), and run `python3 scripts/wiki_lint.py`.
Production language only: this is a real application for real people — never describe it with throwaway-trial vocabulary (see the language-discipline rule in `wiki/SCHEMA.md`; lint enforces it). The town is MaiCity — that name only (former two-word town name retired for branding).
North star: people first — relationships, hospitality, serendipity;
grounded on a small pilot city archetype (part-time council, clerk-led),
never a named specific city in docs.
