#!/usr/bin/env bash
# ============================================================================
# Recipe Validator
# Asserts that every recipe in this repo is actually installable, and that the
# counts advertised in the READMEs match the files on disk.
#
# Checks:
#   1. Task recipes follow the format in CONTRIBUTING.md and have a README row
#      (scripts/lint-recipes.sh)
#   2. The skills generated from them are up to date and inside the limits of the
#      Agent Skills spec (scripts/build-skills.sh --check)
#   3. Subagent files set name + description, and never allowed-tools. `tools` is
#      optional, as subagents/README.md and the Claude Code docs both say
#   4. Subagent tools/disallowedTools are comma-separated strings, not YAML lists
#   5. Skill files open with frontmatter on line 1 and set a description
#   6. Hook JSON uses the nested event -> matcher -> hooks schema with a type
#   7. Every JSON file parses
#   8. No em dash (U+2014) or en dash (U+2013) anywhere
#   9. Recipe counts and headline totals in README.md match the real file counts
#  10. Every recipe file is linked from the README.md catalog
#  11. Every link to a file in this repo points at a file that exists, including
#      the links in YAML that the CI link check does not glob
#  12. Every hook script the settings example runs exists in hooks/
#  13. .claude-plugin/marketplace.json matches what scripts/build_marketplace.py
#      generates from the files on disk, so a new recipe cannot be left out
#      of the installable plugins
#
# Hook behavior (exit codes and stderr on replayed payloads) is tested
# separately by scripts/test-hooks.sh.
#
# Usage: bash scripts/validate-recipes.sh
# Exits 1 if any check fails.
# ============================================================================
set -uo pipefail

cd "$(dirname "$0")/.." || exit 1

FAILURES=0

# python3 on Linux and macOS, python on Git Bash for Windows
if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON=python
else
  echo "FAIL  no python3 or python on PATH" >&2
  exit 1
fi

fail() {
  echo "FAIL  $*" >&2
  FAILURES=$((FAILURES + 1))
}

pass() {
  echo "ok    $*"
}

frontmatter() {
  # Print the YAML frontmatter of a file, or nothing if line 1 is not "---"
  awk 'NR==1 && $0 !~ /^---[[:space:]]*$/ { exit } NR==1 { next } /^---[[:space:]]*$/ { exit } { print }' "$1"
}

# --------------------------------------------------------------------------
# 1 + 2. Task recipes and the skills generated from them
# --------------------------------------------------------------------------
echo "== task recipes"
if bash scripts/lint-recipes.sh; then
  pass "recipes/ follows the format and is indexed in README.md"
else
  fail "recipes/ has format problems (listed above)"
fi
if bash scripts/build-skills.sh --check; then
  pass "skills/ is up to date with recipes/"
else
  fail "skills/ is stale or a recipe cannot become a skill (listed above)"
fi

# --------------------------------------------------------------------------
# 3 + 4. Subagents
# --------------------------------------------------------------------------
echo "== subagents"
for f in subagents/*.md; do
  [[ "$(basename "$f")" == "README.md" ]] && continue

  fm=$(frontmatter "$f")
  if [[ -z "$fm" ]]; then
    fail "$f: no YAML frontmatter opening on line 1"
    continue
  fi

  # Only name and description are required. `tools` is optional: omit it and the
  # agent inherits every tool available to subagents.
  bad=0
  for key in name description; do
    grep -qE "^${key}:[[:space:]]*[^[:space:]]" <<<"$fm" || { fail "$f: frontmatter has no $key"; bad=1; }
  done

  if grep -qE '^allowed-tools:' <<<"$fm"; then
    fail "$f: uses allowed-tools, which is not a subagent field (use tools)"
    bad=1
  fi
  if grep -qE '^(tools|disallowedTools):[[:space:]]*$' <<<"$fm"; then
    fail "$f: tools/disallowedTools must be a comma-separated string, not a YAML list"
    bad=1
  fi

  [[ $bad -eq 0 ]] && pass "$f"
done

# --------------------------------------------------------------------------
# 5. Skills
# --------------------------------------------------------------------------
echo "== skills"
for f in skills/*/SKILL.md; do
  fm=$(frontmatter "$f")
  if [[ -z "$fm" ]]; then
    fail "$f: no YAML frontmatter opening on line 1"
    continue
  fi
  if ! grep -qE '^description:[[:space:]]*[^[:space:]]' <<<"$fm"; then
    fail "$f: frontmatter has no description"
    continue
  fi
  pass "$f"
done

# --------------------------------------------------------------------------
# 6 + 7. JSON validity and hook schema
# --------------------------------------------------------------------------
echo "== json"
for f in mcp-configs/*.json hooks/*.json settings/*.json .claude-plugin/*.json renovate.json; do
  [[ -e "$f" ]] || continue
  if "$PYTHON" -c "import json,sys; json.load(open(sys.argv[1], encoding='utf-8'))" "$f"; then
    pass "$f parses"
  else
    fail "$f: invalid JSON"
  fi
done

if [[ -f hooks/settings-hook-examples.json ]]; then
  if "$PYTHON" scripts/check_hook_schema.py hooks/settings-hook-examples.json; then
    pass "hooks/settings-hook-examples.json uses the nested hook schema"
  else
    fail "hooks/settings-hook-examples.json: hook schema is wrong"
  fi
fi

# --------------------------------------------------------------------------
# 8. Banned dashes
# --------------------------------------------------------------------------
echo "== dashes"
if "$PYTHON" scripts/check_dashes.py; then
  pass "no em dash or en dash in tracked files"
else
  fail "em dash (U+2014) or en dash (U+2013) found"
fi

# --------------------------------------------------------------------------
# 9. Advertised recipe counts match reality
# --------------------------------------------------------------------------
echo "== counts"
count_files() {
  find "$1" -maxdepth 1 -name '*.md' ! -name 'README.md' | wc -l | tr -d ' '
}

N_TASKS=$(find recipes -name '*.md' | wc -l | tr -d ' ')
N_SUBAGENTS=$(count_files subagents)
N_WORKFLOWS=$(count_files workflows)
N_TEMPLATES=$(count_files agents-md)
# Hand-written skills only: a generated one is its recipe in another format
N_SKILLS=$(grep -L '^<!-- Generated from recipes/' skills/*/SKILL.md | wc -l | tr -d ' ')
N_MCP=$(find mcp-configs -maxdepth 1 -name '*.json' | wc -l | tr -d ' ')
N_HOOKS=$(find hooks -maxdepth 1 \( -name '*.sh' -o -name '*.json' \) | wc -l | tr -d ' ')

TOTAL=$((N_TASKS + N_SUBAGENTS + N_WORKFLOWS + N_TEMPLATES + N_SKILLS + N_MCP + N_HOOKS))
echo "      tasks=$N_TASKS subagents=$N_SUBAGENTS hooks=$N_HOOKS skills=$N_SKILLS mcp=$N_MCP workflows=$N_WORKFLOWS templates=$N_TEMPLATES total=$TOTAL"

expect_text() {
  local file="$1" want="$2"
  if grep -qF -- "$want" "$file"; then
    pass "$file says '$want'"
  else
    fail "$file does not say '$want', which is the real count"
  fi
}

expect_text README.md "**$TOTAL copy-paste recipes**"
expect_text README.md "## Task Recipes ($N_TASKS)"
expect_text README.md "### Subagents ($N_SUBAGENTS)"
expect_text README.md "### Hooks ($N_HOOKS)"
expect_text README.md "### Convention Skills ($N_SKILLS)"
expect_text README.md "### MCP Configs ($N_MCP)"
expect_text README.md "### Workflows ($N_WORKFLOWS)"
expect_text README.md "### AGENTS.md Templates ($N_TEMPLATES)"

# The install picture shows the line `npx skills add` prints
N_ALL_SKILLS=$(find skills -mindepth 2 -maxdepth 2 -name SKILL.md | wc -l | tr -d ' ')
for f in docs/readme/install-*.svg; do
  expect_text "$f" "Found $N_ALL_SKILLS skills"
done

# Every recipe file must be listed in the root catalog
echo "== catalog coverage"
while IFS= read -r f; do
  if ! grep -qF "$f" README.md; then
    fail "$f is not linked from README.md"
  fi
done < <(
  find subagents workflows agents-md -maxdepth 1 -name '*.md' ! -name 'README.md'
  find hooks -maxdepth 1 \( -name '*.sh' -o -name '*.json' \)
  find mcp-configs -maxdepth 1 -name '*.json'
  grep -L '^<!-- Generated from recipes/' skills/*/SKILL.md | sed 's|SKILL.md$||'
)

# --------------------------------------------------------------------------
# 11. Links back into this repo point at files that exist
# --------------------------------------------------------------------------
# The CI link check globs Markdown and JSON only, so the blob/main URLs in the
# GitHub issue forms are invisible to it. They are also unresolvable there until
# the branch merges. Check them against the working tree instead, which catches
# a rename in any file type and needs no network.
echo "== self links"
SELF_PREFIX="https://github.com/Sagargupta16/agent-recipes/blob/main/"
while IFS= read -r target; do
  if [[ -e "$target" ]]; then
    pass "blob/main/$target exists"
  else
    fail "$target is linked as ${SELF_PREFIX}$target but is not in the repo"
  fi
done < <(
  grep -rhoE "${SELF_PREFIX}[A-Za-z0-9._/-]+" . --exclude-dir=.git |
    sed "s|^${SELF_PREFIX}||" | sort -u
)

# --------------------------------------------------------------------------
# 12. Hook scripts named in the settings example exist
# --------------------------------------------------------------------------
echo "== hook wiring"
while IFS= read -r script; do
  if [[ -f "hooks/$script" ]]; then
    pass "settings example runs hooks/$script, which exists"
  else
    fail "hooks/settings-hook-examples.json runs .claude/hooks/$script, but hooks/$script is not in the repo"
  fi
done < <(grep -oE '\.claude/hooks/[A-Za-z0-9._-]+\.sh' hooks/settings-hook-examples.json | sed 's|^\.claude/hooks/||' | sort -u)

# --------------------------------------------------------------------------
# 13. Plugin marketplace is in sync with the recipes
# --------------------------------------------------------------------------
echo "== marketplace"
if "$PYTHON" scripts/build_marketplace.py --check; then
  pass ".claude-plugin/marketplace.json is up to date"
else
  fail ".claude-plugin/marketplace.json is stale: run python scripts/build_marketplace.py"
fi

# --------------------------------------------------------------------------
echo ""
if [[ $FAILURES -eq 0 ]]; then
  echo "All recipe checks passed."
  exit 0
fi
echo "$FAILURES check(s) failed."
exit 1
