# Contributing to MaiCity

## Getting started

MaiCity is pre-code (Phase 0, foundation). There is no app to run yet — the
planned one-command start is:

```bash
docker compose up
# then open http://localhost:3000 (web app, API, Postgres, Demo City seed data)
```

Until Phase 1 lands, the useful contributions are docs, evaluation packets
(public council packets with hand-checked briefing answers), and the
command-line Packet Copilot spike described in plan.md. See FOUNDATION.md
for the planned stack and repo layout.

## How work happens

- Check the public roadmap and open issues before starting anything big.
- Open an issue first for new modules or breaking changes. Small fixes can go straight to a PR.
- Every PR needs tests. No drive-by PRs without them.
- Keep the stack boring. New dependencies need a reason in the PR description.
- Every user-facing string goes through i18n. No hardcoded English in components.
- Accessibility is not a follow-up. Keyboard navigable and screen reader friendly, or it does not ship.

## Code of Conduct

Be the kind of contributor a city clerk would trust with public records. The full Code of Conduct lives in CODE_OF_CONDUCT.md.

## License & Developer Certificate of Origin

By contributing, you agree your contributions are licensed under Apache 2.0.
Sign off commits with the Developer Certificate of Origin:
`git commit -s` (adds a `Signed-off-by:` line).
