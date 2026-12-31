# Workflows

> End-to-end guides that combine several recipes into complete development workflows.

Workflows show you how to chain task recipes, subagents, hooks, and skills together for real-world scenarios. Each workflow walks through a full development cycle from start to finish.

A name like `/pr-review` is the [task recipe](../README.md#task-recipes-32) with that name, installed as a skill. Installed as a plugin it is `/agent-recipes:pr-review`. In an agent where you do not type skill names, ask for it in words ("use the pr-review skill") or paste the recipe's prompt.

---

## Available Workflows

| Workflow | Scenario | Steps | Link |
|----------|----------|:-----:|------|
| New Feature | Build a feature from scratch | 6 | [new-feature.md](new-feature.md) |
| Bug Fix | Find, fix, and verify a bug | 5 | [bug-fix.md](bug-fix.md) |
| Code Migration | Migrate between frameworks or versions | 6 | [code-migration.md](code-migration.md) |
| PR Review Cycle | Review, iterate, and approve a PR | 5 | [pr-review-cycle.md](pr-review-cycle.md) |
| Project Setup | Set up an agent for a new project | 5 | [project-setup.md](project-setup.md) |

---

## How to Use Workflows

Workflows are reference guides, not scripts. Use them by:

1. **Reading the workflow** for your current task
2. **Following the steps** in order, adapting to your project
3. **Using the suggested recipes** at each step (task recipes, subagents, etc.)
4. **Skipping steps** that don't apply to your situation

### Workflow Notation

Each workflow uses this format:

- **Step title** -- what to do
- **Mode** -- which Claude Code permission mode to use. In another agent, read `plan` as "look, do not edit" and `default` as the normal mode
- **Recipes** -- which task recipes, subagents, or tools to use
- **Example prompts** -- copy-paste prompts to get started

The permission modes are `default`, `plan`, `acceptEdits`, `auto`, `dontAsk`, and `bypassPermissions`. These workflows only use two of them: `plan` for analysis, where Claude cannot change files, and `default` for implementation. Toggle between them with `shift+tab`. There is no "Code mode" -- `default` is the normal one.

---

## Combining Workflows

Workflows can be chained. Common combinations:

| Situation | Workflow Chain |
|-----------|---------------|
| New project, first feature | Project Setup -> New Feature |
| Bug reported in production | Bug Fix -> PR Review Cycle |
| Framework upgrade | Code Migration -> PR Review Cycle |
| New feature with review | New Feature -> PR Review Cycle |

---

## Tips

- Workflows are guidelines, not rigid scripts -- adapt them to your project
- Use `plan` mode for analysis and strategy, `default` mode for implementation
- Delegate specialized work to subagents (test runner, code reviewer, etc.)
- Run hooks automatically instead of remembering manual steps
- Review each step's output before moving to the next
