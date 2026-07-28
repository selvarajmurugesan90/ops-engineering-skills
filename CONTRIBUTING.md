# Contributing to Ops Engineering Skills

Thanks for considering a contribution. This project's whole value is
community-verified, production-grade guidance — contributions that add
real depth (not restated documentation) are the most valuable kind.

## Ways to contribute

- **Fix or deepen an existing skill** — add a missed pitfall, a better
  worked example, a more accurate version caveat.
- **Add a new skill** to an existing domain — see
  [`docs/SKILLS_INDEX.md`](docs/SKILLS_INDEX.md) or
  [`spec/authoring-guide.md`](spec/authoring-guide.md) for the current
  full list of 22 domains (`devops`, `devsecops`, `cloud`,
  `kubernetes-platform`, `cicd-tooling`, `gitops-argo-ecosystem`,
  `policy-and-governance-tooling`, `iac-and-automation-tooling`,
  `security-scanning-tooling`, `enterprise-collaboration`,
  `observability-and-platform-extras`,
  `standards-and-compliance-frameworks`, `site-reliability-engineering`,
  `ai-agent`, `mlops`, `database-operations`,
  `messaging-and-data-orchestration`, `service-mesh-and-api-gateway`,
  `serverless-and-alternative-compute`, `internal-developer-platform`,
  `incident-tooling-and-itsm`, `role-based-engineering-practices`).
- **Propose a new domain** — open an issue first describing the domain
  and 5–8 candidate skills, so scope and naming can be agreed before you
  write content.
- **Improve tooling** — the validator (`scripts/validate_skills.py`), the
  installer (`installers/install.sh`), or CI.

## Adding a skill: step by step

1. Fork the repo and create a branch: `git checkout -b add-skill/<name>`.
2. Copy the template:
   ```bash
   cp -r template/skill-template plugins/<domain>/skills/<skill-name>
   ```
3. Fill in `SKILL.md` following **every** required section in
   [`spec/authoring-guide.md`](spec/authoring-guide.md). Do not skip
   Common pitfalls or the Worked example — these are the sections that
   make a skill useful in practice rather than generic.
4. Add cross-references to related skills already in the repo.
5. If you include a script, keep it small, dependency-light, and free of
   real credentials.
6. Validate locally:
   ```bash
   python3 scripts/validate_skills.py
   claude plugin validate .
   ```
7. Open a pull request. Fill in the PR template — reviewers will check
   against the same authoring guide.

## Review checklist (what maintainers check)

- [ ] Frontmatter is valid and complete (`name`, `description`, `license`,
      `compatibility`, `metadata.domain`)
- [ ] Folder name matches `name` exactly, kebab-case
- [ ] All 8 required body sections present and substantive (not
      one-liners)
- [ ] No secrets/credentials in examples or scripts
- [ ] No destructive command presented as a safe default
- [ ] Cross-references resolve to real files
- [ ] `scripts/validate_skills.py` and `claude plugin validate .` pass

## Style

- Prefer concrete commands/config over abstract advice.
- Write descriptions and steps so a fresh agent session, with no other
  context, can act on them correctly.
- Keep vendor-neutral by default; label vendor-specific steps explicitly.

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

## License

By contributing, you agree your contribution is licensed under the
repository's [Apache-2.0 License](LICENSE).
