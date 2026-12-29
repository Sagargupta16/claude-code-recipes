# CLAUDE.md

> Stacks on the workspace root `CLAUDE.md`, which loads by itself. Only what the code does not show.

Public collection of copy-paste Claude Code recipes (commands, subagents, hooks, skills, MCP configs, workflows, CLAUDE.md templates), also installable as a plugin marketplace. No application code.

## Run and check

```
bash scripts/validate-recipes.sh
bash scripts/test-hooks.sh
shellcheck -S style hooks/*.sh scripts/*.sh
claude plugin validate --strict .
```

CI runs these plus a link check, with the hook tests on Ubuntu, macOS and Windows. `test-hooks.sh` needs `jq` and `git`.

## Not visible in the code

- `.claude-plugin/marketplace.json` is generated: change the recipes or `scripts/build_marketplace.py`, then run `python scripts/build_marketplace.py`. Its version comes from the newest `CHANGELOG.md` heading, so a new heading needs a rebuild too.
- Read `CONTRIBUTING.md` before adding or changing a recipe; it holds the format for each type. A new recipe goes into its directory's `README.md`, the root `README.md` catalog and `cheatsheet.md`. The validator checks only the root one.

## Gotchas

- Hooks run on users' machines: they must work on bash 3.2 (macOS) and Git Bash, and block with exit 2, because exit 1 lets the action through. A hook change comes with cases in `scripts/test-hooks.sh`.

## Rules here

- A recipe works once its file is copied: no further setup, no paid service and no specific API key.
- Recipes are generic and self-contained: no project-specific conventions, no "read this other file first".
- Keep the layout flat, and add no application code.