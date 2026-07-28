#!/usr/bin/env python3
"""Validate every SKILL.md in plugins/ against the repo's authoring guide.

Checks:
  - YAML frontmatter parses and has required fields (name, description)
  - name is kebab-case, <=64 chars, matches parent folder name
  - description is 1-1024 chars
  - metadata.domain matches the plugin's top-level domain folder
  - all 8 required body sections are present
  - relative cross-reference links in "Cross-references" point to real files
  - no obvious hardcoded secret patterns in the file

Exit code is non-zero if any file fails.
"""
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("This validator requires PyYAML: pip install pyyaml", file=sys.stderr)
    sys.exit(2)

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGINS_DIR = REPO_ROOT / "plugins"

REQUIRED_SECTIONS = [
    "## Purpose",
    "## When to use",
    "## Prerequisites & environment",
    "## Step-by-step guidance",
    "## Best practices",
    "## Common pitfalls",
    "## Worked example",
    "## Cross-references",
]

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),  # AWS access key id
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"(?i)password\s*=\s*['\"][^'\"<${]{6,}['\"]"),
]


def find_skill_files():
    return sorted(PLUGINS_DIR.glob("*/skills/*/SKILL.md"))


def parse_frontmatter(text, path, errors):
    if not text.startswith("---"):
        errors.append(f"{path}: missing YAML frontmatter (must start with '---')")
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path}: malformed frontmatter block")
        return {}, text
    try:
        fm = yaml.safe_load(parts[1]) or {}
    except yaml.YAMLError as e:
        errors.append(f"{path}: invalid YAML frontmatter: {e}")
        return {}, text
    body = parts[2]
    return fm, body


def validate_file(path, errors, warnings):
    text = path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text, path, errors)
    if not fm:
        return

    domain = path.parent.parent.parent.name
    skill_dir_name = path.parent.name

    name = fm.get("name")
    if not name:
        errors.append(f"{path}: frontmatter missing required 'name'")
    else:
        if name != skill_dir_name:
            errors.append(
                f"{path}: name '{name}' does not match folder name '{skill_dir_name}'"
            )
        if len(name) > 64 or not NAME_RE.match(name):
            errors.append(
                f"{path}: name '{name}' must be kebab-case, <=64 chars, no leading/trailing/double hyphens"
            )

    description = fm.get("description")
    if not description or not isinstance(description, str):
        errors.append(f"{path}: frontmatter missing required 'description'")
    elif not (1 <= len(description.strip()) <= 1024):
        errors.append(f"{path}: description length must be 1-1024 chars")

    if not fm.get("license"):
        warnings.append(f"{path}: no 'license' field set (recommended: Apache-2.0)")

    metadata = fm.get("metadata") or {}
    fm_domain = metadata.get("domain")
    if not fm_domain:
        warnings.append(f"{path}: metadata.domain not set")
    elif fm_domain != domain:
        errors.append(
            f"{path}: metadata.domain '{fm_domain}' does not match plugin folder '{domain}'"
        )

    for section in REQUIRED_SECTIONS:
        if section not in body:
            errors.append(f"{path}: missing required section '{section}'")

    for pattern in SECRET_PATTERNS:
        if pattern.search(text):
            errors.append(f"{path}: possible hardcoded secret matching pattern {pattern.pattern!r}")

    # Validate relative cross-reference links resolve to real files
    for match in re.finditer(r"\[[^\]]+\]\((\.\./[^)]+\.md)\)", body):
        rel_target = match.group(1)
        resolved = (path.parent / rel_target).resolve()
        if not resolved.exists():
            errors.append(f"{path}: cross-reference target does not exist: {rel_target}")


def main():
    files = find_skill_files()
    if not files:
        print("No SKILL.md files found under plugins/*/skills/*/ — nothing to validate.")
        return 0

    errors = []
    warnings = []
    seen_names = {}

    for path in files:
        validate_file(path, errors, warnings)
        fm, _ = parse_frontmatter(path.read_text(encoding="utf-8"), path, [])
        name = fm.get("name")
        if name:
            if name in seen_names:
                errors.append(
                    f"{path}: duplicate skill name '{name}' also used by {seen_names[name]}"
                )
            else:
                seen_names[name] = path

    print(f"Validated {len(files)} skill(s).")

    if warnings:
        print(f"\n{len(warnings)} warning(s):")
        for w in warnings:
            print(f"  WARN  {w}")

    if errors:
        print(f"\n{len(errors)} error(s):")
        for e in errors:
            print(f"  FAIL  {e}")
        print("\nValidation FAILED.")
        return 1

    print("\nValidation PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
