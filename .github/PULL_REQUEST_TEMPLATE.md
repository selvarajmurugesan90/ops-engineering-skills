## What this PR does

<!-- New skill? Fix to an existing skill? Tooling change? -->

## Checklist

- [ ] Frontmatter is complete and valid (`name`, `description`, `license`, `compatibility`, `metadata.domain`)
- [ ] Folder name matches `name`, kebab-case
- [ ] All 8 required body sections present (see `spec/authoring-guide.md`)
- [ ] No secrets/credentials in examples or scripts
- [ ] No destructive command presented as a safe default without a warning
- [ ] Cross-references resolve to real files
- [ ] `python3 scripts/validate_skills.py` passes
- [ ] `claude plugin validate .` passes
