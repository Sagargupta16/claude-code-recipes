# Contributing to Agent Recipes

Thank you for contributing! This guide explains how to add recipes, improve existing ones, and get your PR merged.

---

## Ways to Contribute

| Contribution | Description |
|-------------|-------------|
| **New recipe** | Add a task recipe, subagent, convention skill, hook, MCP config, or workflow |
| **Improve a recipe** | Better prompts, additional edge cases, clearer instructions |
| **Fix a bug** | Recipe that doesn't work as expected |
| **Add a template** | New AGENTS.md template for a specific use case |
| **Try one in another agent** | Tell us whether [What Works Where](README.md#what-works-where) is right for Codex, Grok Build (Cursor), Copilot or the one you use |
| **Documentation** | Improve README files, add examples, fix typos |

---

## Adding a New Recipe

### 1. Choose the right category

| Category | Directory | File Format | Use Case |
|----------|-----------|-------------|----------|
| Task recipe | `recipes/<category>/` | `name.md` | A developer task as a prompt, for any agent |
| Subagent | `subagents/` | `name.md` | Specialized agent definitions |
| Convention skill | `skills/name/` | `SKILL.md` | How code should look in one area |
| Hook | `hooks/` | `name.sh` | Event-triggered automation |
| MCP Config | `mcp-configs/` | `name.json` | External tool integrations |
| Workflow | `workflows/` | `name.md` | End-to-end development guides |
| Template | `agents-md/` | `name.md` | AGENTS.md templates |

Is it something the agent should *do*? Then it is a task recipe. Is it something the agent should *know*? Then it is a convention skill.

### 2. Follow the format requirements

#### Task recipes (`recipes/<category>/name.md`)

````markdown
# Recipe Title

> One sentence: what this recipe does.

## When to Use

- When [the situation]
- Before [another situation]
- Prerequisites: [what has to be there]

## The Prompt

```
The whole prompt, ready to paste. Nothing else goes inside this fence.
```

## Example

### Input
What the user gives.

### Output
What the agent answers, realistic and in full.

## Customization Tips

- How to adapt the prompt to another language, stack or rule

## Cost

Optional. A range for one run and what drives it.

## Tags

`tag1` `tag2`
````

- The sections come in this order. `## Cost` is the only optional one
- The `>` line on line 3 and the When to Use bullets become the description of the skill built from the recipe. An agent reads that text to decide when to load it, so write the bullets as situations ("When ...", "Before ..."). A Prerequisites bullet is left out of the description
- The file name is the skill name, so it is kebab-case and unique across all categories
- The prompt works in **any** agent. Say what to do, not which product's tool to use: "search the code for callers", not "use the Grep tool". Name a command line tool only when the task needs it (`gh`, `npm audit`)
- The prompt says what the agent must not do: change code in a review, push, delete, print a secret
- The prompt says how the answer looks, so two runs give the same shape
- No code fence inside the prompt: GitHub would end the block there. Indent the lines instead
- Keep the example apart from the prompt. `scripts/extract-prompt.sh` prints only the prompt
- Tags are lowercase, in backticks: the category plus the language, framework or concern. No difficulty tag

Then build the skill. Never edit the result by hand:

```bash
bash scripts/lint-recipes.sh
bash scripts/build-skills.sh
```

#### Subagents (`subagents/*.md`)

```markdown
---
name: agent-name
model: [haiku|sonnet|opus]
description: One-line description
tools: Read, Glob, Grep
disallowedTools: Write, Edit
---

# Role

[Who this agent is and what it specializes in]

# Instructions

[Step-by-step instructions for the agent]

# Output Format

[How the agent should format its response]
```

- `name` and `description` are required. A file with a `name` and no `description` is skipped, and the reason only shows under `--debug`
- The allowlist field is `tools`, a **comma-separated string**. It is optional: omit it and the agent inherits every tool available to subagents. There is no `allowed-tools` field for subagents: it is an unrecognized key, so the agent silently inherits every tool including `Edit` and `Write`
- Add `disallowedTools: Write, Edit` to any agent whose description promises it is read-only
- Must define a clear role and specialty
- Must include structured output format
- Should handle edge cases gracefully

#### Convention skills (`skills/name/SKILL.md`)

```markdown
---
name: skill-name
description: What this skill covers and when to apply it
---

# Skill Name

> One-line description

## Rules

1. Rule with rationale
2. Rule with rationale

## Patterns

### Pattern Name
[Example code - good and bad]

## Anti-patterns
- Thing to avoid - why
```

- Must open with YAML frontmatter on line 1. `description` is what drives auto-triggering, so write it as "what it covers plus when to use it"
- Must be domain-specific (one topic per skill)
- Must include concrete examples (good and bad)
- Must explain *why*, not just *what*
- Keep under 350 lines

#### Hooks (`hooks/*.sh`)

```bash
#!/usr/bin/env bash
set -euo pipefail

# Description comment block
# Supported tools: [list]
# Install: instructions
```

- Must use `#!/usr/bin/env bash` shebang
- Must use `set -euo pipefail`
- Must auto-detect tools (don't hardcode paths)
- Must exit 0 on success and **2** to block. Exit 1 does not block: the action proceeds and the transcript just shows a hook error notice
- Must read event data from the JSON payload on stdin (`.tool_name`, `.tool_input.file_path`, `.tool_input.command`), not from invented `CLAUDE_*` variables
- Must handle missing tools gracefully (skip, don't crash)
- Must run on bash 3.2, the bash macOS ships: no `mapfile`, no associative arrays, no `${var,,}`
- Must come with cases in `scripts/test-hooks.sh`: one payload it should block or act on, and one it should let through
- To ship it as a plugin, add it to a `recipe-hooks` or `recipe-guards` entry in `scripts/build_marketplace.py`

#### MCP Configs (`mcp-configs/*.json`)

```json
{
  "_comment": ["Description", "Requirements", "Install instructions", "Docs: <url>"],
  "server-name": {
    "command": "npx",
    "args": ["-y", "@scope/package"],
    "env": { ... }
  }
}
```

- Must include `_comment` with description and requirements
- Must use environment variables for secrets (never hardcode)
- Must list what the server exposes under `tools`, in an `_available` key (or `_available_toolsets_*` for a server that groups its tools into toolsets)
- Remote servers need `"type": "http"` alongside `url`. An entry with a `url` and no `type` is read as a stdio server and skipped
- Must not install a package npm marks deprecated. Check with `npm view <package> deprecated` before you submit
- The `Docs:` URL must return 200

#### Workflows (`workflows/*.md`)

```markdown
# Workflow: Name

> One-line description

## Overview
[Table with phases, modes, recipes used, time estimates]

## Step N: Title
**Mode**: [`plan` | `default`]
[Instructions with example prompts]

## Checklist
- [ ] Verification items
```

- Must include an overview table
- Must specify a real permission mode for each step (`default`, `plan`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`). "Code mode" is not one of them
- Must reference specific recipes to use at each step
- Must end with a verification checklist

### 3. Update the index

Add your recipe to:
- The root `README.md` catalog table, and the counts there
- The `cheatsheet.md` quick reference
- The folder's `README.md`, where it has one

Then build the skills and the plugin marketplace, which pick up new files on their own:

```bash
bash scripts/build-skills.sh
python scripts/build_marketplace.py
```

### 4. Test your recipe

Run the validator first. It catches the mechanical mistakes, so review time goes on the content instead:

```bash
bash scripts/validate-recipes.sh
bash scripts/test-hooks.sh
```

The validator checks the format of the task recipes, that `skills/` is up to date, subagent and skill frontmatter, the hook config schema, JSON validity, banned dash characters, that every link back into this repo points at a file that exists, that every hook script the settings example runs exists, that the recipe counts in `README.md` match the files on disk, and that `.claude-plugin/marketplace.json` is up to date. `test-hooks.sh` replays payloads against every hook and asserts its exit code and stderr. CI runs both, plus `shellcheck`, `claude plugin validate --strict` and a link check, on every pull request; the hook tests run on Ubuntu, macOS and Windows.

Then verify by hand that:

- [ ] You ran the prompt in at least one real agent, on a real codebase, and the output was right without a second question. Name the agent and the model in the PR
- [ ] The recipe works out of the box (no extra setup required)
- [ ] File names use kebab-case
- [ ] Markdown renders correctly on GitHub
- [ ] Shell scripts are executable and pass `shellcheck -S style`
- [ ] JSON files are valid (no trailing commas, proper escaping)
- [ ] Every URL you added returns 200
- [ ] The recipe doesn't require paid services or specific API keys
- [ ] Examples are generic (not tied to a specific project)

---

## PR Guidelines

### Branch naming

```
feat/add-[recipe-name]-[category]
fix/[recipe-name]-[description]
docs/[description]
```

### Commit format

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat(recipes): add accessibility-audit
fix(hooks): handle missing eslint in pre-commit
docs(skills): add error handling examples to typescript-strict
```

### PR description

Opening a PR gives you [this template](.github/PULL_REQUEST_TEMPLATE.md) pre-filled. It asks for:

- **What**: Which recipe you're adding or changing
- **Why**: What problem it solves or what it improves
- **Testing**: How you verified it works, with the command you ran and what you saw

### Review process

1. Open a PR against `main`
2. Ensure the recipe follows format requirements
3. A maintainer will review within a few days
4. Address any feedback
5. PR is squash-merged

---

## Style Guide

- **Language**: Write in clear, direct English
- **Mood**: Use imperative mood ("Run the tests" not "You should run the tests")
- **Formatting**: Use standard GitHub-Flavored Markdown
- **Code blocks**: Always specify the language (`typescript`, `bash`, `json`)
- **No emojis**: Keep content professional and accessible
- **Line length**: Wrap prose at ~100 characters (not enforced strictly)
- **Examples**: Always include both "good" and "bad" examples where relevant

---

## Questions?

Open an issue if you're unsure about:
- Which category a recipe belongs in
- Whether a recipe idea is in scope
- How to format something

We're happy to help!
