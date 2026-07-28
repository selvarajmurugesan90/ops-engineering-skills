# SEO / Discoverability Checklist

Everything in this file happens **after** you create the GitHub repo — I
can't set GitHub repo metadata (topics, social preview image, description
field) from here, since that requires the actual repo to exist and
authenticated API/`gh` access. Do these before or right after your first
push.

## 1. Repo metadata (GitHub → Settings → General)

- **Description** (used as the meta description in search results and link
  previews): paste this exactly —
  > Open-source, cross-agent Agent Skills for DevOps, DevSecOps, Cloud,
  > Kubernetes/platform engineering, CI/CD tooling, GitOps/Argo, policy,
  > security scanning, SRE, standards/compliance, database operations,
  > messaging/data orchestration, service mesh/API gateways, serverless,
  > internal developer platforms, MLOps, AgentOps, and enterprise
  > collaboration. Build once, use in Claude Code, GitHub Copilot, OpenAI
  > Codex, Cursor and Gemini CLI.
- **Website field**: link to `docs/SKILLS_INDEX.md` (or a GitHub Pages
  site if you build one later).
- **Topics** — GitHub caps repos at **20 topics**, so this is a curated
  top-20 from the full keyword set (the long tail — every tool name like
  `jenkins`, `argocd`, `trivy`, `sonarqube`, `kafka`, `mlflow`, etc. — lives
  in the README keywords footer and `package.json` instead, where there's
  no cap):
  ```
  claude-skills agent-skills github-copilot openai-codex devops devsecops
  cloud-engineering kubernetes mlops gitops argocd terraform jenkins sre
  compliance security jira confluence open-source developer-tools ai-agents
  ```
- **Social preview image**: Settings → General → Social preview. A simple
  1280×640 image with the project name + a few representative domain names
  reads well in link unfurls (Slack, Twitter/X, LinkedIn) and improves
  click-through from shared links — with 22 domains now, don't try to fit
  them all, pick 5-6 recognizable ones (Kubernetes, DevSecOps, MLOps,
  AgentOps, Databases).

## 2. README (already applied in this build)

- H1 title contains the primary keyword phrase ("Ops Engineering Skills").
- First paragraph explicitly names Claude Code, GitHub Copilot, OpenAI
  Codex, Cursor, Gemini AI — these are the actual high-volume search terms
  people use, not just "AI agents."
- A visible keyword footer block (search engines and GitHub's own search
  weight body text, not just topics).
- Badges (license, spec compliance, PRs welcome) — small trust signals that
  affect click-through in search result snippets and in awesome-list
  entries.

## 3. Long-tail SEO via content

- `docs/SKILLS_INDEX.md` lists every individual skill by name with a
  one-line description and a direct link — each skill name becomes a
  long-tail search target (e.g. "terraform ci cd pipeline skill claude").
  Keep this file current whenever skills are added.
- Individual `SKILL.md` `description` fields are also crawled/indexed by
  GitHub code search and by any registry that ingests agentskills.io-
  compliant repos — write them for humans first, but don't bury the
  concrete tool names (Terraform, Kubernetes, Terraform, SBOM, MCP, etc.)
  inside vague language.

## 4. External listings (do after the repo is public and validated)

- Submit to the [agentskills.io](https://agentskills.io) community
  showcase/registry.
- Open a PR to relevant `awesome-*` lists (e.g. `awesome-claude-skills`,
  `awesome-agent-skills`, `awesome-mcp` if MCP-adjacent content applies).
- Cross-link from any blog post / LinkedIn announcement directly to the
  GitHub repo URL (external backlinks are the single strongest SEO lever
  for a new repo).

## 5. Naming consistency

Use the exact string **"ops-engineering-skills"** consistently as: the
GitHub repo name, the `name` field in `.claude-plugin/marketplace.json`,
the `package.json` `name`, and in every external listing/link. Search
engines and GitHub's own ranking reward consistent, unambiguous naming —
avoid also calling it "Ops Skills Foundry" or other prior working names
anywhere public.

## 6. Before you publish — resolved

`REPLACE_WITH_GITHUB_ORG` has already been replaced with `selvarajmurugesan90`
throughout `README.md`, `package.json`, and `.claude-plugin/marketplace.json`
— nothing left to do here before pushing to
`github.com/selvarajmurugesan90/ops-engineering-skills`.
