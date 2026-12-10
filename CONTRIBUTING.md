# Contributing to MaiCity

## Getting started

MaiCity is a production-directed application in Phase 0 (foundation): the
front-end app in `app/index.html` runs live in any browser today, and the
backend services land in Phase 1. The planned one-command full-stack start is:

```bash
docker compose up
# then open http://localhost:3000 (web app, API, Postgres, Demo City seed data)
```

Until Phase 1 lands, the useful contributions are the application in `app/`,
docs, evaluation packets (public council packets with hand-checked briefing
answers), and the command-line Packet Copilot described in plan.md. See
FOUNDATION.md for the stack and repo layout, and the wiki
(`wiki/index.md`) for the compiled project knowledge.

> Language discipline: this is a real application for real people — never
> describe it with throwaway-trial vocabulary (see the lint list in
> `wiki/SCHEMA.md`). Demo City is the named *practice town* feature; the
> application itself is production software under construction.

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
