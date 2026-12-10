# AI engine — plug in any LLM, maximized safely

**The soul of the application is LLMs/AI** — briefings, memory reflection,
living-town reflection, taste adaptation. Anybody can plug their choice
in as the engine via one **OpenAI-compatible contract**
(base URL + key + model; `/chat/completions`, `/models`, `/embeddings`)
— local servers (Ollama-style `localhost:11434/v1`), hosted providers,
or **no AI at all** (core runs complete; plan.md Modes A/B/C).

## Maximization levers (docs/LLM.md)

Versioned "town soul" system prompt (ours, models replaceable) ·
budgeted memory injection (observations, not raw logs — LoCoMo) ·
tool calling against the Ledger (search/cite/draft-for-approval) ·
structured-output briefings · streaming into surfaces · **eval-gated
model switching** (regression = loud warning + rollback) · fallback
chains local→none · cost/latency governors · capability probing
(streaming/JSON/tools/vision) instead of assumption.

## Settings UX (built in app/)

Mode cards with plain-language egress consequences · presets (local
Ollama-style, hosted OpenAI-style) · endpoint/key/model fields ·
capability toggles · **real test-connection probe** (local: `/models`;
hosted: minimal chat ping; honest CORS/mixed-content translation) ·
device-only persistence with key-safety warning (real deploy: town
server encrypted vault) · header engine pill + "powered by ⟨model⟩"
on Packet Copilot.

## Connections

- [memory-systems.md](memory-systems.md) — what the engine remembers, and the eval gate
- [trust-and-citation.md](trust-and-citation.md) — rules no engine may break
- [free-forever.md](free-forever.md) — Mode C/A/B cost honesty; core never metered

## Sources

`docs/LLM.md` (design), `docs/STACK.md` §6, `plan.md` Modes A/B/C; Ollama OpenAI-compatibility docs.
