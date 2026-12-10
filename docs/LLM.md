# The AI engine: plug in any LLM, maximize it safely

> The soul of MaiCity is LLMs/AI — they make the town *alive*
> (briefings, memory reflection, sim reflection, taste adaptation).
> This document designs the settings menu that lets anybody plug in
> their choice of model as the engine, and the guardrails that keep a
> bad or mismatched engine from harming trust. Built settings UI:
> `app/index.html` → "AI Engine" panel (real test-connection probe).

## 1. One contract: OpenAI-compatible, three values

The lingua franca of 2026: **`base_url` + `api_key` + `model`** speaking
`POST /chat/completions` (streaming supported), plus `/models` and
`/embeddings` where available — Ollama (localhost:11434/v1, key ignored,
chat/streaming/JSON/tools/vision/embeddings), LM Studio-style local
servers, and most hosted providers all speak some form of it. MaiCity
therefore needs **one adapter**, not N integrations:

```
Settings { mode, base_url, api_key?, model, capabilities{}, tested_at }
  mode: none | local | hosted        (plan.md Modes C / B / A)
```

Capability detection, not assumption: probe `/models`, then feature-
check (streaming, JSON mode, tool calling, vision) and store a
capability profile per endpoint+model. A model that can't do tools
gets retrieval-only briefings; one without embeddings uses FTS;
nothing silently degrades — the settings panel says what the engine
can and can't do *for this town*.

## 2. Modes (privacy is a setting, not a footnote)

| Mode | Data leaves the box? | Cost | Use when |
|---|---|---|---|
| **None (C)** | Never | $0 | Always fully functional core — records, map, help, build, votes |
| **Local (B)** | Never | Hardware the town owns | Privacy-first briefings; needs a real GPU box at city hall — honest docs say so |
| **Hosted (A)** | Packet text goes to the provider the council chose | Council's key, per-token | Easiest start; strongest models; redaction defaults on |

Every mode change shows its egress consequence in plain words *in the
settings UI itself*. Constituent personal data is redacted before any
hosted call by default (MEMORY.md §5); belief/health data never enters
personal memory regardless of mode (SPIRIT.md/HELP.md).

## 3. Maximizing the engine (the levers that matter)

1. **A versioned "town soul" system prompt** — cite-or-silence,
   brief-don't-decide, show gaps, plain language (procedural memory,
   reviewed in git). The model is replaceable; the soul is ours.
2. **Budgeted memory injection** — relevant *observations* (temporal
   civic facts + opt-in personal facts), never raw dumps (LoCoMo:
   observations > logs; large-context example-dumping degrades
   quality — "context rot," Lacuna GenUI paper). Token budget
   allocated: system > cited sources > memory > conversation.
3. **Tool calling against the Ledger** — `search_packets`,
   `get_temporal_facts`, `parcel_lookup`, `draft_minutes` (human
   approves), `route_question`. The model *asks the town*, it doesn't
   invent the town; tool results arrive with citations attached.
4. **Structured outputs** — briefing cards are schema-validated JSON
   (decides / costs / asks / gaps / citations) with repair-retry, so
   UI rendering never depends on prose parsing luck.
5. **Streaming into the surfaces** — tokens stream into Packet
   Copilot cards, citation chips pop as their sources arrive, the
   constellation pulses while the engine "thinks." Aliveness is UX.
6. **Eval-gated switching** — changing model/endpoint runs the town
   eval subset (§MEMORY.md) in settings: citation accuracy, temporal
   correctness, superseded-fact leakage. Regression = loud warning +
   one-click rollback to the previous engine. *Plug in anything;
   trust nothing unmeasured.*
7. **Fallback chains** — hosted fail → local → no-AI graceful states,
   never broken UI. Briefing jobs queue offline and complete when
   connectivity returns (local-first sync, STACK.md).
8. **Cost/latency governors** — per-packet token budgets, context
   windows sized to the *actual* endpoint, nightly reflection batches
   instead of per-message reflection (Mem0 ops discipline).

## 4. Settings UX (as built in `app/`)

Mode cards (None/Local/Hosted with egress line each) · presets
(Local server: `http://localhost:11434/v1`; Hosted: `https://api.openai.com/v1`
— both fully editable) · endpoint / key (password field) / model ·
capability toggles (Briefings, Memory reflection, Search embeddings,
Living reflections) · **Test connection** (real probe: `/models` for
local, minimal chat ping for hosted; honest error translation for
CORS/mixed-content/key/model failures) · Save persists to
localStorage with the key-storage warning in plain sight · header
**engine pill** shows the live engine; Packet Copilot shows
"powered by ⟨model⟩" when connected.

Security (real deployment): keys live in the town server's encrypted
vault, never in git/logs/exports; browser-only storage is the
Phase-0 stance and is labeled as such. Server-side calls to
localhost/private endpoints are allowlisted to the town box itself
(SSRF guard) — a hosted MaiCity never proxies arbitrary internal URLs.

## 5. Roadmap

1. **Now:** settings panel + real probe + persistence + engine pill (this commit).
2. **Phase 1:** server-side engine service (adapter + capability probe +
   eval-gate runner), streaming briefings wired to Packet Copilot,
   vault storage, redaction pipeline for Mode A.
3. **Phase 2:** tool-calling against the Ledger, memory reflection
   batches (Mem0-style ops), fallback chains, cost dashboards
   (informational only — free-forever rule: metering informs, never gates).

## Sources

Ollama OpenAI compatibility (endpoint/features) — ollama.com/blog/openai-compatibility ;
OpenAI-compatible API pattern — packet.ai/blog/migrating-openai-compatible-endpoint ;
repo research: docs/MEMORY.md §8 (Mem0, LoCoMo, GenUI personalization via Lacuna),
docs/STACK.md §6, plan.md Modes A/B/C.
