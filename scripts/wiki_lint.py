#!/usr/bin/env python3
"""Wiki lint: links resolve, index covers every page, log format, no orphans, production language.

Usage: python3 scripts/wiki_lint.py   (exit 1 on any failure)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
failures = []

pages = sorted(WIKI.rglob("*.md"))
page_set = set(pages)

# 1. Every relative markdown link resolves.
link_re = re.compile(r"\[[^\]]*\]\(([^)#]+)(?:#[^)]*)?\)")
inbound = {p: 0 for p in pages}
for page in pages:
    text = page.read_text(encoding="utf-8")
    for target in link_re.findall(text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (page.parent / target).resolve()
        if not resolved.exists():
            failures.append(f"BROKEN LINK {page.relative_to(ROOT)} -> {target}")
        elif resolved in page_set and resolved != page:
            inbound[resolved] += 1

# 2. Index covers every content page (meta pages exempt).
index_text = (WIKI / "index.md").read_text(encoding="utf-8")
META = {"SCHEMA.md", "index.md", "log.md"}
for page in pages:
    if page.name in META and page.parent == WIKI:
        continue
    rel = page.relative_to(WIKI).as_posix()
    if rel not in index_text:
        failures.append(f"NOT IN INDEX {rel}")

# 3. Log entries follow '## [YYYY-MM-DD] type | Title'.
log_re = re.compile(r"^## \[\d{4}-\d{2}-\d{2}\] (ingest|query|lint|decision|create) \| .+$", re.M)
log_text = (WIKI / "log.md").read_text(encoding="utf-8")
entries = len(re.findall(r"^## ", log_text, re.M))
valid = len(log_re.findall(log_text))
if entries != valid:
    failures.append(f"LOG FORMAT {valid}/{entries} entries match required prefix")

# 4. Orphan pages (no inbound links) — warn only for concept/entity pages.
for page, count in inbound.items():
    if count == 0 and page.parent != WIKI:
        failures.append(f"ORPHAN (no inbound links) {page.relative_to(ROOT)}")

# 5. Production language: no throwaway-trial vocabulary for the application.
FORBIDDEN = re.compile(r"(?<![\w.])prototype\b|\bmock\b|demo\s+city", re.I)
EXEMPT = {"SCHEMA.md", "AGENTS.md", "log.md"}
SCAN = (
    list(WIKI.rglob("*.md"))
    + list((ROOT / "docs").glob("*.md"))
    + [ROOT / "README.md", ROOT / "FOUNDATION.md", ROOT / "CONTRIBUTING.md", ROOT / "app" / "index.html", ROOT / "plan.md"]
)
for f in SCAN:
    if f.name in EXEMPT or not f.exists():
        continue
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if FORBIDDEN.search(line):
            failures.append(f"FORBIDDEN WORD {f.relative_to(ROOT)}:{i} — production language only (see wiki/SCHEMA.md)")

if failures:
    print("WIKI LINT FAILED:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print(f"WIKI LINT OK: {len(pages)} pages, links resolve, index complete, log format valid ({valid} entries)")
