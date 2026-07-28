# Security Policy

## Scope

This repository distributes **documentation and reference scripts** (Agent
Skills) — it does not run a hosted service. Security issues we care about
include:

- A skill that recommends an insecure practice as a "best practice" or
  safe default (e.g. disabling certificate validation, weakening IAM
  policies, hardcoding secrets, unsafe deserialization).
- A bundled reference script (`scripts/` under any skill) that contains a
  real vulnerability (injection, path traversal, unsafe `eval`, etc.).
- Supply-chain concerns in the repository's own tooling (`scripts/`,
  `.github/workflows/`, `installers/install.sh`).

## Reporting a vulnerability

Please **do not open a public issue** for a security concern. Instead:

1. Use GitHub's private vulnerability reporting: **Security → Report a
   vulnerability** on this repository, or
2. Email the maintainers at the address listed in the repository's GitHub
   profile / `MAINTAINERS.md`.

Include the affected skill or file path, the concern, and — if applicable —
a safer alternative. We aim to acknowledge reports within 5 business days.

## Supported versions

This project is distributed as content (skills), not a versioned runtime.
The `main` branch is always the supported version; tagged releases receive
fixes only for issues discovered before the next tag.

## Disclosure

Once a fix is merged, we credit the reporter (unless they prefer to remain
anonymous) in the relevant pull request and, for significant issues, in the
release notes.
