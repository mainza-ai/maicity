# Free forever — no pricing wall

**The software is free forever.** Apache 2.0, no per-seat fees, no
feature gates, no required third-party account/credit card/API key.
Metered services (Google maps/model APIs/hosted tiers) may exist only
as *optional enhancements around* a complete free self-hosted core —
they buy convenience, never capability.

## The test (every PR)

*Can a town with only a $5 VPS and no credit card run this fully,
forever?* If no: optional enhancement with a documented free fallback,
or it doesn't ship.

## Audited defaults (free path first)

Maps: self-hosted PMTiles · Geocoding: self-hosted Nominatim · Sync:
self-hosted ElectricSQL · Realtime: self-hosted WebSockets · DB: own
Postgres · AI: Mode C (none) works fully, Mode B local, Mode A =
council's own key by choice · Storage: MinIO · Auth: passkeys in own DB.

Full audit table + funding-without-walls model:
`docs/FREE.md`. Origin: plan.md sustainability ("self-hosted software
is free forever; never gate features behind hosted").

## Connections

- [maps.md](maps.md) — the worked example: Google metered, own tiles free
- [memory-systems.md](memory-systems.md) — export/delete rights are exit-freedom
- [../overview.md](../overview.md) — principle #2 (No lock-in, no pricing wall)

## Sources

`docs/FREE.md` (charter + 2026-12-12 repo-wide audit), `plan.md` Sustainability.
