#!/usr/bin/env python3
"""MaiCity smoke checks (stdlib only): structure, links, PWA assets.

Usage: python3 scripts/smoke.py   (exit 1 on any failure)
"""
import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app" / "index.html"
failures = []

text = APP.read_text(encoding="utf-8")
HTMLParser().feed(text)

ids = re.findall(r'id="([^"]+)"', text)
for dup, n in Counter(ids).items():
    if n > 1:
        failures.append(f"DUPLICATE ID {dup} x{n}")

for anchor in sorted(set(re.findall(r'href="#([^"]+)"', text))):
    if anchor not in ids:
        failures.append(f"BROKEN ANCHOR #{anchor}")

for ref in sorted(set(re.findall(r'(?:src|href)="\.\./([^"#]+)"', text))):
    if not (ROOT / ref).exists():
        failures.append(f"MISSING FILE {ref}")

# PWA: manifest parses, icons exist; service worker present and caches the shell.
manifest = json.loads((ROOT / "app" / "manifest.webmanifest").read_text(encoding="utf-8"))
for icon in manifest.get("icons", []):
    p = (ROOT / "app" / icon["src"]).resolve()
    # manifest icon paths are relative to the manifest URL (app/)
    rel = icon["src"].replace("../", "", 1)
    if not (ROOT / rel).exists():
        failures.append(f"MANIFEST ICON MISSING {icon['src']}")
sw = (ROOT / "app" / "sw.js").read_text(encoding="utf-8")
if "maicity-shell" not in sw or "index.html" not in sw:
    failures.append("SW missing shell cache list")

# Persistence hooks the UI depends on stay wired.
for needle in ["maicityStamps", "maicityCandles", "maicityBoardPosts", "maicityBuildCells", "maicityZip", "zipFeeds", "manifest.webmanifest", "serviceWorker"]:
    if needle not in text:
        failures.append(f"MISSING HOOK {needle}")

if failures:
    print("SMOKE FAILED:")
    for f in failures:
        print(" -", f)
    sys.exit(1)
print(f"SMOKE OK: {len(ids)} ids unique, anchors resolve, refs exist, PWA manifest+sw present, persistence hooks wired")
