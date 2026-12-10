# Diagrams — everything so far, in Mermaid

> One-page visual map of the whole project. Source-of-truth text lives in
> [overview.md](overview.md) and the linked docs; if a diagram and a doc
> disagree, the doc wins and the diagram gets fixed (log it).

## 1. The whole system

```mermaid
flowchart TD
    subgraph PEOPLE["People - seven doors"]
        MEMBER["Member"]
        CLERK["Clerk - the champion"]
        STAFF["Staff and attorney"]
        RESIDENT["Resident"]
        PRESS["Press"]
        NEWCOMER["Newcomer"]
        STUDENT["Student and first-timer"]
    end

    DOORS["Five Doors plus welcome desk and Demo City practice town"]

    subgraph APP["MaiCity application"]
        SHELL["Next.js PWA shell<br/>DOM semantics always - a11y, print, i18n"]
        GPU["GPU tiers<br/>WebGPU flagship - WebGL2 - Calm"]
        SURFACES["Living surfaces<br/>Constellation - Build map - Help - Quiet Room - Passport"]
        SYNC["Local-first sync<br/>ElectricSQL default - PowerSync spike"]
        API["FastAPI modular monolith<br/>roles - audit log - writes mediated"]
    end

    subgraph DATA["Data and memory"]
        PG[("Postgres canonical<br/>the town Ledger")]
        CIVIC["Civic memory<br/>temporal facts with validity windows"]
        PERSONAL["Personal memory<br/>opt-in - TTL - separate silo"]
        PROC["Procedural memory<br/>prompts and playbooks in git"]
        FTS["Retrieval<br/>FTS plus pgvector hybrid"]
    end

    INGEST["Docling ingestion<br/>packets - OCR - page provenance"]
    AI["Model adapters<br/>hosted key - local - none"]
    GATES["Safety gates<br/>safeguarding - consent - civic neutrality"]

    PEOPLE --> DOORS
    DOORS --> SHELL
    SHELL --> GPU
    GPU --> SURFACES
    SURFACES --> SYNC
    SYNC <--> API
    API --> PG
    INGEST --> PG
    PG --> FTS
    FTS --> CIVIC
    FTS --> AI
    AI -.->|briefings with citations| SURFACES
    PG -.-> PERSONAL
    PROC -.-> AI
    GATES -.->|constrains| APP
    GATES -.->|constrains| PERSONAL
```

## 2. The council week loop

```mermaid
flowchart LR
    PREP["Prepare<br/>packet runway - citations - honesty box"]
    MEET["Meet<br/>Live Meeting Mode - comment river"]
    DECIDE["Decide<br/>gavel stamp - budget seesaw"]
    FOLLOW["Follow through<br/>mission board - owners and deadlines"]
    REPORT["Report<br/>plain-language portal - 30-second answers"]
    MEMORY["Town memory grows<br/>temporal facts - superseded, never erased"]

    PREP --> MEET
    MEET --> DECIDE
    DECIDE --> FOLLOW
    FOLLOW --> REPORT
    REPORT --> MEMORY
    MEMORY --> PREP
```

## 3. Data and memory flow

```mermaid
flowchart LR
    SRC["Public records<br/>packets - minutes - votes"]
    DOC["Docling parse<br/>layout - tables - OCR - provenance"]
    PG[("Postgres<br/>canonical Ledger")]
    RET["Hybrid retrieval<br/>full-text plus vectors"]
    TEMP["Temporal facts<br/>valid from - superseded at"]
    BRIEF["Packet Copilot briefings<br/>every claim cites its page"]
    EVAL["Town eval set<br/>temporal and adversarial questions"]

    SRC --> DOC
    DOC --> PG
    PG --> RET
    RET --> TEMP
    TEMP --> BRIEF
    EVAL -.->|gates every change| BRIEF
    EVAL -.->|gates| RET

    subgraph SILO["Personal memory - separate silo"]
        PREF["Resident preferences<br/>explicit opt-in only"]
        FORGET["Forget everything<br/>one tap - verified purge"]
    end

    PREF -.->|never joined to| PG
    FORGET -.-> PREF
```

## 4. Roadmap and gates

```mermaid
flowchart TD
    P0["Phase 0 - Foundation<br/>done: repo - wiki - application - research"]
    P1["Phase 1 - Wedge and core<br/>cited Packet Copilot - eval set - spikes"]
    G1{"Gate 1<br/>blind backtest passed?"}
    P2["Phase 2 - Capture and memory<br/>Live Meeting - Mission Tracker - pilot"]
    G2{"Gate 2<br/>clerk saves time?"}
    P3["Phase 3 - The clerk week<br/>packet builder - minutes - question queue"]
    P4["Phase 4 - The rest<br/>only when a pilot city asks by name"]

    P0 --> P1
    P1 --> G1
    G1 -->|yes| P2
    G1 -->|no - fix briefing first| P1
    P2 --> G2
    G2 -->|yes| P3
    G2 -->|no - redesign with clerk| P2
    P3 --> P4
```

## Connections

- [overview.md](overview.md) — the prose synthesis behind diagram 1
- [roadmap.md](roadmap.md) — gates and open decisions behind diagram 4
- [concepts/memory-systems.md](concepts/memory-systems.md) — diagram 3 in depth
- [../docs/FRONTIER.md](../docs/FRONTIER.md) — the constellation of diagram 1, drawn in the application
