#!/usr/bin/env bash
# Universal installer for ops-engineering-skills.
#
# Copies (or symlinks) one or more domain plugins' skills into any
# directory an AI agent scans for SKILL.md files — works regardless of
# whether that agent has native marketplace/plugin support.
#
# Usage:
#   ./install.sh --plugin <devops|devsecops|cloud|ai-agent|mlops|all> --target <dir> [--symlink]
#
# Examples:
#   ./install.sh --plugin all --target .claude/skills
#   ./install.sh --plugin devsecops --target .codex/skills
#   ./install.sh --plugin cloud --target .github/skills --symlink

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PLUGINS_DIR="${REPO_ROOT}/plugins"

VALID_PLUGINS=(devops devsecops cloud kubernetes-platform cicd-tooling gitops-argo-ecosystem policy-and-governance-tooling iac-and-automation-tooling security-scanning-tooling enterprise-collaboration observability-and-platform-extras standards-and-compliance-frameworks site-reliability-engineering ai-agent mlops database-operations messaging-and-data-orchestration service-mesh-and-api-gateway serverless-and-alternative-compute internal-developer-platform incident-tooling-and-itsm role-based-engineering-practices)

PLUGIN=""
TARGET=""
USE_SYMLINK=false

usage() {
  echo "Usage: $0 --plugin <${VALID_PLUGINS[*]// /|}|all> --target <dir> [--symlink]"
  echo
  echo "  --plugin   Which domain plugin's skills to install, or 'all'"
  echo "  --target   Destination directory (created if it doesn't exist)"
  echo "  --symlink  Symlink into target instead of copying (useful while developing skills)"
  exit "${1:-0}"
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --plugin)
      PLUGIN="$2"; shift 2 ;;
    --target)
      TARGET="$2"; shift 2 ;;
    --symlink)
      USE_SYMLINK=true; shift ;;
    -h|--help)
      usage 0 ;;
    *)
      echo "Unknown argument: $1" >&2
      usage 1 ;;
  esac
done

if [[ -z "${PLUGIN}" || -z "${TARGET}" ]]; then
  echo "Error: --plugin and --target are both required." >&2
  usage 1
fi

is_valid_plugin() {
  local candidate="$1"
  for p in "${VALID_PLUGINS[@]}"; do
    [[ "$candidate" == "$p" ]] && return 0
  done
  return 1
}

if [[ "${PLUGIN}" != "all" ]] && ! is_valid_plugin "${PLUGIN}"; then
  echo "Error: unknown plugin '${PLUGIN}'. Valid options: ${VALID_PLUGINS[*]} all" >&2
  exit 1
fi

mkdir -p "${TARGET}"

install_one() {
  local plugin_name="$1"
  local src="${PLUGINS_DIR}/${plugin_name}/skills"

  if [[ ! -d "${src}" ]]; then
    echo "Warning: no skills directory found for plugin '${plugin_name}' at ${src}" >&2
    return
  fi

  local count=0
  for skill_dir in "${src}"/*/; do
    [[ -d "${skill_dir}" ]] || continue
    local skill_name
    skill_name="$(basename "${skill_dir}")"
    local dest="${TARGET}/${skill_name}"

    if [[ "${USE_SYMLINK}" == true ]]; then
      rm -rf "${dest}"
      ln -s "$(cd "${skill_dir}" && pwd)" "${dest}"
    else
      rm -rf "${dest}"
      cp -r "${skill_dir}" "${dest}"
    fi
    count=$((count + 1))
  done
  echo "Installed ${count} skill(s) from '${plugin_name}' into ${TARGET}"
}

if [[ "${PLUGIN}" == "all" ]]; then
  for p in "${VALID_PLUGINS[@]}"; do
    install_one "${p}"
  done
else
  install_one "${PLUGIN}"
fi

echo "Done. Point your agent's skill discovery at: ${TARGET}"
