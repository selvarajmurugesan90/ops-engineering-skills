# Validation Report — v1.0.0

Comprehensive validation pass covering the complete repository: 296 skills
across 22 domains spanning the enterprise engineering stack — DevOps,
DevSecOps, Cloud, the full Kubernetes ecosystem, the Argo family, policy
tooling, security scanning tooling, SRE, standards/compliance, database
operations, messaging/data orchestration, service mesh/API gateways,
serverless compute, internal developer platforms, incident/ITSM tooling,
MLOps, AgentOps, and role-based engineering practices. Re-run these checks
locally with `python3 scripts/validate_skills.py` and
`claude plugin validate .` before every subsequent release.

## Scope

**296 skills across 22 domains**, plus the marketplace manifest, 22 plugin
manifests, the universal installer, and the CI validator itself.

| # | Domain | Plugin | Skills |
|---|---|---|---|
| 1 | DevOps | `devops-skills` | 16 |
| 2 | DevSecOps | `devsecops-skills` | 17 |
| 3 | Cloud (AWS/Azure/GCP/OCI/on-prem) | `cloud-skills` | 14 |
| 4 | Kubernetes Platform | `kubernetes-platform-skills` | 35 |
| 5 | CI/CD Tooling | `cicd-tooling-skills` | 13 |
| 6 | GitOps / Argo Ecosystem | `gitops-argo-skills` | 11 |
| 7 | Policy & Governance Tooling | `policy-governance-skills` | 3 |
| 8 | IaC & Automation Tooling | `iac-automation-skills` | 14 |
| 9 | Security Scanning Tooling | `security-tooling-skills` | 15 |
| 10 | Enterprise Collaboration | `enterprise-collaboration-skills` | 3 |
| 11 | Observability & Platform Extras | `platform-extras-skills` | 16 |
| 12 | Standards & Compliance Frameworks | `standards-compliance-skills` | 4 |
| 13 | Site Reliability Engineering | `sre-skills` | 6 |
| 14 | AgentOps / AI-Agent | `ai-agent-skills` | 20 |
| 15 | MLOps | `mlops-skills` | 22 |
| 16 | Database Operations | `database-operations-skills` | 23 |
| 17 | Messaging & Data Orchestration | `data-messaging-skills` | 13 |
| 18 | Service Mesh & API Gateway | `service-mesh-gateway-skills` | 11 |
| 19 | Serverless & Alternative Compute | `serverless-compute-skills` | 10 |
| 20 | Internal Developer Platform | `idp-skills` | 20 |
| 21 | Incident Tooling & ITSM | `itsm-tooling-skills` | 6 |
| 22 | Role-Based Engineering Practices | `role-based-practices-skills` | 4 |
| | **Total** | | **296** |

## Results

| Check | Result |
|---|---|
| `claude plugin validate .` (marketplace manifest, 22 plugins listed) | ✔ Pass, 0 errors, 0 warnings |
| `claude plugin validate` on all 22 individual plugin manifests | ✔ Pass, 0 errors, 0 warnings on every one |
| `scripts/validate_skills.py` (all 296 skills: frontmatter schema, kebab-case naming ≤64 chars, description length, `metadata.domain` consistency, required section presence/order, cross-reference resolution, duplicate-name check, hardcoded-secret pattern scan) | ✔ Pass, 0 errors, 0 warnings |
| Full repo-wide empty-directory check (every `plugins/*/skills/*/` folder confirmed to contain an actual `SKILL.md`, not just an empty stub) | ✔ 0 empty directories |
| Cross-reference integrity across all 296 skills, including deep chains through the "complete deployment from scratch" integration skills that sequence 5-10 other skills each | ✔ 0 broken links |
| Duplicate skill names across all 296 skills / 22 domains | ✔ None found |
| Hardcoded secret pattern scan (AWS access key IDs, PEM private keys, inline passwords) | ✔ None found — all examples use placeholders |
| Destructive-command review across the full repo (`terraform destroy`, `kubectl delete namespace`, force-push, Velero restore overwrite, Argo CD auto-prune, chaos experiments in production, etcd restore, Ceph pool deletion, Cassandra `TRUNCATE`/`DROP KEYSPACE`, Neo4j unscoped `DETACH DELETE`, ChatOps destructive runbook execution, etc.) | ✔ Every instance found is explicitly flagged with a warning and a safer alternative — none presented as a safe default |
| Universal installer (`installers/install.sh`) — `VALID_PLUGINS` list covers all 22 domains; tested `--plugin all` and individual-domain installs into fresh temp directories | ✔ Installs all 296 / correct per-domain counts, files present and readable |
| Full repo-wide markdown link check (856+ links across every `.md` file, not just `SKILL.md`) | ✔ 0 broken links (7 intentional illustrative placeholders in `template/`, `spec/`, and one changelog code-fence example confirmed benign) |
| Tool-vs-generic differentiation (e.g. tool-specific skills cross-reference their generic conceptual counterparts instead of restating them — verified across dozens of pairs: `sast-integration` vs. SonarQube/Fortify, `gitops-workflow` vs. the Argo-specific skills, `secrets-management` vs. Sealed Secrets/ESO/Vault, `experiment-tracking` vs. MLflow/W&B, `feature-flag-configuration-launchdarkly-and-unleash` vs. OpenFeature) | ✔ Manually spot-checked across the full domain set |
| "Complete deployment from scratch" integration skills — verified genuinely distinct per-environment mechanics, not a find-replace of the cloud/target name (e.g. IRSA vs. Azure AD Workload Identity vs. GKE Workload Identity Federation vs. OKE's Basic/Enhanced tier gate vs. kubeadm's mandatory etcd backup) | ✔ Confirmed distinct across all 30 deployment-from-scratch skills |
| Code-knowledge-graph skill (GitNexus/Graphify/CodeGraph) — technical accuracy verified against the actual public repos, not secondhand summaries | ✔ Confirmed accurate; GitNexus's PolyForm Noncommercial license (not fully permissive) is explicitly flagged as a real commercial-use factor |
| Certification-vs-compliance framing on standards/compliance skills | ✔ Explicit in all 4 standards-and-compliance-frameworks skills |

## Known gaps / follow-ups for maintainers

- **`claude plugin validate` is not run in CI** — a maintainer with the CLI installed should run it before tagging a release. This full pass ran it locally against the marketplace and all 22 plugins.
- **GitHub topics field caps at 20** — the full keyword set across 22 domains is far larger; `docs/SEO_CHECKLIST.md` lists a curated top-20 for the actual GitHub "Topics" field, with the long tail living in the README keywords footer and `package.json`.
- **Scale is intentionally bounded, not exhaustive** — 296 skills across 22 domains is broad but not literally "every tool in the market." The repository deliberately stays within an "ops engineering" scope (general software development, data analytics, technical writing, and business-automation skills are out of scope by design). Further domains/tools are follow-up contributions via the `new-skill-proposal` issue template.
- **No live-tool smoke test across every target agent** — validation confirms `claude plugin validate` passes and the installer places files correctly, but does not include an actual live install-and-invoke pass inside GitHub Copilot, OpenAI Codex, Cursor, or Gemini CLI. Do this before broad public announcement.
- **Technical accuracy was authored, not externally fact-checked** — content follows consistent accuracy constraints (no fabricated CVEs/benchmarks/version numbers, defensible version ranges only) and passes automated schema validation, but no subject-matter-expert review has occurred for tool-specific claims across the full breadth (e.g. exact Terragrunt dependency-block behavior, exact Cassandra compaction tuning, exact Kubewarden WASM policy syntax). Recommend maintainers with hands-on experience in specific tool areas spot-check before this is publicly announced as authoritative.
