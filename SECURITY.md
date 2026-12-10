# Security policy

## Supported versions

MaiCity is pre-release (Phase 0, foundation). Security fixes are applied to
`main` only until a first tagged release exists.

| Version   | Supported          |
| --------- | ------------------ |
| `main`    | :white_check_mark: |
| < release | :x:                |

## Reporting a vulnerability

Please **do not** open a public issue for a security vulnerability.

Use GitHub private vulnerability reporting:

1. Go to the repository's **Security** tab.
2. Choose **Report a vulnerability**.

Alternatively, email the maintainer at mainza@gmail.com with the subject
`[security] MaiCity vulnerability report`.

Include, if you can: affected component, steps to reproduce, impact, and any
suggested fix. Please give maintainers a reasonable chance to fix the issue
before disclosing it publicly.

## Scope notes

MaiCity is designed for public bodies. Treat these as security-critical from
day one (see `FOUNDATION.md` and `plan.md`):

- Constituent messages and personal data classification.
- Role-based access (member, clerk, staff, attorney, public) and audit logs.
- The guarantee that no member-to-member deliberation channel exists outside a
  noticed meeting (open-meeting law).
- AI briefings: every claim must cite its source; council data leaves an
  instance only when that council chooses a hosted model.
