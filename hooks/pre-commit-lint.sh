#!/usr/bin/env bash
# ============================================================================
# Pre-commit Lint Hook
# Runs the project linter on staged files before git commit.
# Exits 2 to block the commit if linting errors are found. Exit 2 is the only
# code a PreToolUse hook can block with; any other non-zero code lets the
# commit through and only prints a hook error notice.
#
# Supported linters:
#   JavaScript/TypeScript: eslint, biome
#   Python: ruff, flake8, black --check
#   Go: golangci-lint
#   Rust: cargo clippy
#   General: prettier --check
#
# Event: PreToolUse, matcher "Bash" with if: "Bash(git commit *)"
# Install: Copy to .claude/hooks/ and add to .claude/settings.json
# ============================================================================
set -euo pipefail

# Send everything this hook and the linters print to stderr. On PreToolUse the
# message Claude sees is stderr; stdout only reaches the debug log, so leaving
# the diagnostics there makes "fix the issues above" point at nothing.
exec 1>&2

# --------------------------------------------------------------------------
# Detect staged files
# --------------------------------------------------------------------------
# -z: without it git quotes a name holding a quote, backslash, tab or newline,
# which then matches no extension below. The "./" keeps a linter from reading a
# name that starts with "-" as an option or "@" as an argument file.
STAGED_FILES=()
while IFS= read -r -d '' name; do
  STAGED_FILES+=("./$name")
done < <(git diff --cached --name-only -z --diff-filter=ACM 2>/dev/null)

if [[ ${#STAGED_FILES[@]} -eq 0 ]]; then
  echo "[lint-hook] No staged files to lint."
  exit 0
fi

# --------------------------------------------------------------------------
# Helper: check if a command exists
# --------------------------------------------------------------------------
has_cmd() {
  command -v "$1" &>/dev/null
}

# --------------------------------------------------------------------------
# Helper: filter files by extension
# --------------------------------------------------------------------------
# Sets MATCHED to the staged files whose name matches the pattern
match_files() {
  local pattern="$1" f
  MATCHED=()
  for f in "${STAGED_FILES[@]}"; do
    if [[ "$f" =~ $pattern ]]; then
      MATCHED+=("$f")
    fi
  done
}

ERRORS=0

# --------------------------------------------------------------------------
# JavaScript / TypeScript
# --------------------------------------------------------------------------
match_files '\.(js|jsx|ts|tsx|mjs|cjs)$'

if [[ ${#MATCHED[@]} -gt 0 ]]; then
  if has_cmd eslint; then
    echo "[lint-hook] Running ESLint on staged JS/TS files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 eslint --no-warn-ignored --max-warnings=0 || ERRORS=1
  elif has_cmd biome; then
    echo "[lint-hook] Running Biome on staged JS/TS files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 biome check --no-errors-on-unmatched || ERRORS=1
  elif [[ -f node_modules/.bin/eslint ]]; then
    echo "[lint-hook] Running local ESLint on staged JS/TS files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 node_modules/.bin/eslint --no-warn-ignored --max-warnings=0 || ERRORS=1
  fi
fi

# --------------------------------------------------------------------------
# Prettier (any file type)
# --------------------------------------------------------------------------
if has_cmd prettier || [[ -f node_modules/.bin/prettier ]]; then
  PRETTIER_CMD="prettier"
  if ! has_cmd prettier; then
    PRETTIER_CMD="node_modules/.bin/prettier"
  fi
  match_files '\.(js|jsx|ts|tsx|css|scss|json|md|yaml|yml|html|vue|svelte)$'
  if [[ ${#MATCHED[@]} -gt 0 ]]; then
    echo "[lint-hook] Running Prettier check on staged files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 "$PRETTIER_CMD" --check 2>/dev/null || ERRORS=1
  fi
fi

# --------------------------------------------------------------------------
# Python
# --------------------------------------------------------------------------
match_files '\.py$'

if [[ ${#MATCHED[@]} -gt 0 ]]; then
  if has_cmd ruff; then
    echo "[lint-hook] Running Ruff on staged Python files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 ruff check || ERRORS=1
  elif has_cmd flake8; then
    echo "[lint-hook] Running Flake8 on staged Python files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 flake8 || ERRORS=1
  fi

  if has_cmd black; then
    echo "[lint-hook] Running Black format check on staged Python files..."
    printf '%s\0' "${MATCHED[@]}" | xargs -0 black --check --quiet || ERRORS=1
  fi
fi

# --------------------------------------------------------------------------
# Go
# --------------------------------------------------------------------------
match_files '\.go$'

if [[ ${#MATCHED[@]} -gt 0 ]]; then
  if has_cmd golangci-lint; then
    echo "[lint-hook] Running golangci-lint..."
    golangci-lint run --new-from-rev=HEAD || ERRORS=1
  elif has_cmd go; then
    echo "[lint-hook] Running go vet..."
    go vet ./... || ERRORS=1
  fi
fi

# --------------------------------------------------------------------------
# Rust
# --------------------------------------------------------------------------
match_files '\.rs$'

if [[ ${#MATCHED[@]} -gt 0 ]]; then
  if has_cmd cargo; then
    echo "[lint-hook] Running cargo clippy..."
    cargo clippy --all-targets --all-features -- -D warnings 2>/dev/null || ERRORS=1
  fi
fi

# --------------------------------------------------------------------------
# Result
# --------------------------------------------------------------------------
if [[ $ERRORS -ne 0 ]]; then
  echo ""
  echo "[lint-hook] Linting errors found. Commit blocked." >&2
  echo "[lint-hook] Fix the issues above and try again." >&2
  # Exit 2 is the blocking code for PreToolUse. Exit 1 would NOT block.
  exit 2
fi

echo "[lint-hook] All checks passed."
exit 0
