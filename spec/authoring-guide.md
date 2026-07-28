---
title: Skill Authoring Guide
---

# Skill Authoring Guide

This repository packages every skill to the open **Agent Skills** standard
(SKILL.md + YAML frontmatter, see [agentskills.io](https://agentskills.io) for
the canonical spec). This document adds the project-specific conventions
every skill in `ops-engineering-skills` must follow on top of that base spec,
so that content stays consistent, discoverable, and genuinely reusable across
Claude Code, GitHub Copilot, OpenAI Codex, Cursor, Gemini CLI, and any other
agent that implements the standard.

## Folder layout

```
plugins/<domain>/skills/<skill-name>/
├── SKILL.md              # required
├── scripts/               # optional — runnable reference implementations
└── references/            # optional — longer reference material, checklists, diagrams
```

- `<skill-name>` must be kebab-case and must exactly match the `name` field
  in that skill's frontmatter.
- Only add `scripts/` when there is something genuinely runnable to include
  (e.g. a Terraform snippet, a CI YAML fragment, a Python check). Do not add
  an empty placeholder folder.

## Required frontmatter

```yaml
---
name: skill-name-in-kebab-case
description: >
  One to three sentences: what this skill does AND when an agent should
  activate it. Written so the description alone — with no other context —
  is enough for an agent to decide relevance.
license: Apache-2.0
compatibility: "Claude Code, GitHub Copilot, OpenAI Codex, Cursor, Gemini CLI"
metadata:
  domain: devops  # must exactly match the plugin folder name under plugins/ — see the full list below
  maturity: stable | draft
---
```

- `name`: ≤ 64 chars, lowercase alphanumeric + hyphens, no leading/trailing
  or double hyphens.
- `description`: 1–1024 chars. This is the single most important field —
  agents select skills by matching the description against the user's
  request, often with no other context loaded. Be concrete about triggers
  ("use when the user asks to design a CI/CD pipeline, add pipeline gates,
  or troubleshoot a failing deployment stage"), not just a restatement of
  the title.
- `allowed-tools` is optional and experimental per the base spec — omit it
  unless a skill genuinely needs to constrain tool access.
- `metadata.domain` must be exactly one of the current plugin folder names
  under `plugins/`:
  `devops`, `devsecops`, `cloud`, `kubernetes-platform`, `cicd-tooling`,
  `gitops-argo-ecosystem`, `policy-and-governance-tooling`,
  `iac-and-automation-tooling`, `security-scanning-tooling`,
  `enterprise-collaboration`, `observability-and-platform-extras`,
  `standards-and-compliance-frameworks`, `site-reliability-engineering`,
  `ai-agent`, `mlops`, `database-operations`,
  `messaging-and-data-orchestration`, `service-mesh-and-api-gateway`,
  `serverless-and-alternative-compute`, `internal-developer-platform`,
  `incident-tooling-and-itsm`, `role-based-engineering-practices`.
  Proposing a new domain? Open a `new-skill-proposal` issue first — see
  [CONTRIBUTING.md](../CONTRIBUTING.md). `scripts/validate_skills.py`
  enforces that this field matches the skill's actual parent plugin
  folder, so a stale or misspelled value fails CI.

## Required body sections

Every `SKILL.md` body must contain these sections, in this order:

1. **Purpose** — one paragraph: the problem this skill solves and why it
   matters operationally (not just conceptually).
2. **When to use** — a bulleted list of concrete trigger scenarios.
3. **Prerequisites & environment** — tools, versions, accounts, permissions,
   or prior setup an agent/user needs before applying this skill. Be
   specific about version ranges where behavior differs (e.g. "Terraform
   ≥ 1.5 for `import` blocks").
4. **Step-by-step guidance** — the actual how-to, written as instructions
   an agent can execute or relay, not a lecture. Prefer numbered steps and
   concrete commands/config over abstract description.
5. **Best practices** — a bulleted list of the non-obvious "do this, not
   that" guidance that separates production-grade output from a naive
   first draft.
6. **Common pitfalls** — concrete failure modes, with the symptom and the
   fix. This is what most differentiates a useful skill from a tutorial.
7. **Worked example** — one realistic, end-to-end scenario with concrete
   inputs and outputs (a sample config, a sample pipeline, a sample policy)
   — not "it depends," an actual example.
8. **Cross-references** — links to related skills in this repo, using
   relative paths. From `plugins/<domain>/skills/<skill-name>/SKILL.md`:
   a same-domain link is one level up, e.g.
   `[related-skill](../related-skill/SKILL.md)`; a cross-domain link is
   three levels up to reach `plugins/`, then back down into the other
   domain, e.g.
   `[secure-cicd-gates](../../../devsecops/skills/secure-cicd-gates/SKILL.md)`.

## Content rules

- **Guidance must be vendor-neutral by default.** Where a step is genuinely
  tool-specific (e.g. a GitHub Actions YAML block vs. GitLab CI), label it
  as such and, where practical, give the equivalent for at least one
  alternative tool rather than assuming one vendor.
- **No secrets, tokens, or real credentials** in any example — use
  placeholders like `<AWS_ACCOUNT_ID>` or `${SECRET_NAME}`.
- **No destructive commands presented as safe defaults** (e.g. `terraform
  destroy`, `kubectl delete namespace`, force-pushes) without an explicit
  warning and a safer alternative mentioned first.
- **Cite versions, not vibes.** When behavior is version-dependent, say so.
- Keep scripts small, dependency-light, and runnable as reference/starting
  points — not full production systems.

## Validation before merging

Every skill must pass:

```bash
python3 scripts/validate_skills.py
claude plugin validate .
```

See [CONTRIBUTING.md](../CONTRIBUTING.md) for the full contribution and
review workflow.
