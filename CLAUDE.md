# CLAUDE.md

> Stacks on the workspace root `CLAUDE.md`, which loads by itself. Only what the code does not show.

Public collection of copy-paste recipes for AI coding agents: task prompts, subagents, hooks, convention skills, MCP configs, workflows and AGENTS.md templates. People read it on GitHub, install `skills/` with `npx skills add`, or add it as a Claude Code plugin marketplace. All three read the default branch. No application code.

## Run and check

```
bash scripts/validate-recipes.sh
bash scripts/test-hooks.sh
shellcheck -S style hooks/*.sh scripts/*.sh
claude plugin validate --strict .
```

CI runs these plus a link check, with the hook tests on Ubuntu, macOS and Windows. `test-hooks.sh` needs `jq` and `git`.

## Not visible in the code

- `skills/` mixes two kinds. The ones with a `Generated from recipes/` comment come from `bash scripts/build-skills.sh`: change the recipe, never the skill. The other five are written by hand.
- `.claude-plugin/marketplace.json` is generated: change the recipes or `scripts/build_marketplace.py`, then run `python scripts/build_marketplace.py`. Its version comes from the newest `CHANGELOG.md` heading, so a new heading needs a rebuild too. Its `renames` map only grows: it moves people who installed a plugin under an older name.
- `docs/readme/*.svg` are generated: run `python scripts/build_pictures.py` after a change to the `commit-message` recipe, to the number of skills or to one of the four skill descriptions they show. The validator checks only the number.
- Read `CONTRIBUTING.md` before adding or changing a recipe; it holds the format for each type. A new recipe goes into the root `README.md` catalog, `cheatsheet.md` and its directory's `README.md` where there is one. The validator checks only the root one.
- Prompts and example outputs sit in fenced blocks and carry their own `##` headings, so anything that scans a recipe's structure has to skip fences.
- The file names and paths of `recipes/` and `skills/` are public: people link to them and install by name.

## Gotchas

- Hooks run on users' machines: they must work on bash 3.2 (macOS) and Git Bash, and block with exit 2, because exit 1 lets the action through. A hook change comes with cases in `scripts/test-hooks.sh`.

## Rules here

- A task recipe works in any agent: no `/command` syntax, tool names or config paths of one product in the prompt.
- A recipe works once its file is copied: no further setup, no paid service and no specific API key.
- Recipes are generic and self-contained: no project-specific conventions, no "read this other file first".
- What a README says about another agent carries the source and the date, unless it was tried.
- Keep the layout flat, and add no application code.
