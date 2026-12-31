#!/usr/bin/env bash
set -euo pipefail

# Install remote-config-flow-map for Codex and Claude Code from files in the Git repository.
# Set RCFM_BASE_URL when using a different directory of source files.

SKILL="remote-config-flow-map"
BASE_URL="${RCFM_BASE_URL:-https://raw.githubusercontent.com/matechios/commands-archive/main/skills/$SKILL}"
BASE_URL="${BASE_URL%/}"

# Keep in sync with the skill directory (installer itself excluded).
FILES=(
  SKILL.md
  agents/openai.yaml
  assets/THIRD-PARTY-LICENSES.txt
  assets/workflow.html
  references/firebase-production.md
  references/html-workflow.md
  references/readable-layout.md
  references/review.md
  scripts/branches.py
  scripts/build_html.py
  scripts/dev_account.cjs
  scripts/extract_html.py
  scripts/prepare_local.py
  scripts/read_remote_config.cjs
  scripts/review.py
)

if [[ -t 1 && -z "${NO_COLOR:-}" ]]; then
  COLOR_BLUE=$'\033[1;34m'
  COLOR_GREEN=$'\033[1;32m'
  COLOR_RED=$'\033[1;31m'
  COLOR_RESET=$'\033[0m'
else
  COLOR_BLUE=""
  COLOR_GREEN=""
  COLOR_RED=""
  COLOR_RESET=""
fi

info() { printf '%s›%s %s\n' "$COLOR_BLUE" "$COLOR_RESET" "$1"; }
success() { printf '%s✓%s %s\n' "$COLOR_GREEN" "$COLOR_RESET" "$1"; }
error() { printf '%s✗%s %s\n' "$COLOR_RED" "$COLOR_RESET" "$1" >&2; }

printf '\n%sRemote Config Flow Map installer%s\n\n' "$COLOR_BLUE" "$COLOR_RESET"

if ! command -v curl >/dev/null; then
  error "curl is required but was not found."
  exit 1
fi

tmp_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_dir"' EXIT
source_dir="$tmp_dir/source"

# Cache-busting query so raw.githubusercontent.com does not serve stale files right after a push.
cache_bust="v=$(date +%s)"

info "Downloading skill files..."
for file in "${FILES[@]}"; do
  mkdir -p "$source_dir/$(dirname "$file")"
  if ! curl -fLsS --retry 2 "$BASE_URL/$file?$cache_bust" -o "$source_dir/$file" || [[ ! -s "$source_dir/$file" ]]; then
    error "Could not download $file. Check the source URL and network connection."
    exit 1
  fi
done
success "Skill files downloaded."

# Version lives in the SKILL.md heading: "# Remote Config Flow Map · X.Y.Z".
skill_version() { sed -n 's/^# Remote Config Flow Map · \([0-9][0-9.]*\).*/\1/p' "$1" | head -1; }
version="$(skill_version "$source_dir/SKILL.md")"
if [[ -z "$version" ]]; then
  error "The source is incomplete; SKILL.md has no version heading."
  exit 1
fi

# True when version $1 is older than $2.
version_lt() { [[ "$1" != "$2" && "$(printf '%s\n%s\n' "$1" "$2" | sort -V | head -1)" == "$1" ]]; }

# Succeeds (and explains) when $1 holds a newer copy that must not be replaced.
keeps_newer() {
  local previous=""
  if [[ -f "$1/SKILL.md" ]]; then
    previous="$(skill_version "$1/SKILL.md")"
  fi
  if [[ -n "$previous" ]] && version_lt "$version" "$previous" && [[ -z "${RCFM_ALLOW_DOWNGRADE:-}" ]]; then
    error "$2: installed v${previous} is newer than v${version}; kept it. Set RCFM_ALLOW_DOWNGRADE=1 to replace it."
    return 0
  fi
  return 1
}

install_skill() {
  local target="$1"
  local product="$2"
  local previous=""
  if [[ -f "$target/SKILL.md" ]]; then
    previous="$(skill_version "$target/SKILL.md")"
  fi
  mkdir -p "$target"
  rm -rf "$target/agents" "$target/assets" "$target/references" "$target/scripts"
  cp -R "$source_dir/." "$target/"
  if [[ -n "$previous" && "$previous" != "$version" ]]; then
    success "$product: updated v${previous} → v${version}."
  elif [[ -n "$previous" ]]; then
    success "$product: reinstalled v${version}."
  else
    success "$product: installed v${version}."
  fi
}

installed=0
refused=0
if [[ -d "$HOME/.codex" ]]; then
  if keeps_newer "$HOME/.codex/skills/$SKILL" "Codex"; then
    refused=$((refused + 1))
  else
    install_skill "$HOME/.codex/skills/$SKILL" "Codex"
    installed=$((installed + 1))
  fi
else
  info "Codex not found (~/.codex is missing); skipped."
fi
if [[ -d "$HOME/.claude" ]]; then
  if keeps_newer "$HOME/.claude/skills/$SKILL" "Claude Code"; then
    refused=$((refused + 1))
  else
    install_skill "$HOME/.claude/skills/$SKILL" "Claude Code"
    installed=$((installed + 1))
  fi
else
  info "Claude Code not found (~/.claude is missing); skipped."
fi

if (( refused > 0 )); then
  exit 1
fi
if (( installed == 0 )); then
  error "Neither Codex (~/.codex) nor Claude Code (~/.claude) was found; nothing was installed."
  exit 1
fi
info "Open a new session, then run \$$SKILL (Codex) or /$SKILL (Claude Code) in the iOS repo."
printf '\n%sInstallation complete.%s\n\n' "$COLOR_GREEN" "$COLOR_RESET"
