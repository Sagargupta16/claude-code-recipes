# Agent Recipes - Cheatsheet

> One-page quick reference. For full docs, see the [README](README.md). If a recipe installs but does nothing, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

---

## Install

```bash
# Any agent: pick skills and agents from a list
npx skills add Sagargupta16/agent-recipes
```

```text
# Claude Code: whole sets as plugins
/plugin marketplace add Sagargupta16/agent-recipes
/plugin install agent-recipes@agent-recipes
/plugin install recipe-agents@agent-recipes
/plugin install recipe-skills@agent-recipes
/plugin install recipe-hooks@agent-recipes
/plugin install recipe-guards@agent-recipes
```

```bash
# No install: only the prompt of one recipe
bash scripts/extract-prompt.sh recipes/code-review/pr-review.md
```

The paths below are Claude Code's. For other agents, see [What Works Where](README.md#what-works-where).

---

## Task Skills

Type `/name`, or ask for the task in your own words. From the plugin the name is `/agent-recipes:name`.

| Skill | What It Does |
|-------|-------------|
| `/pr-review` | Review a PR, a branch or staged changes |
| `/architecture-review` | Analyze the structure of a codebase |
| `/dependency-audit` | Find outdated, vulnerable or unneeded dependencies |
| `/performance-review` | Find performance bottlenecks |
| `/multi-repo-pr-check` | Check your open PRs across repos |
| `/root-cause-debug` | Find the cause of a bug, fix it, prove it |
| `/refactor` | Restructure code in small, tested steps |
| `/api-endpoint-generator` | Add REST endpoints in the project's style |
| `/ui-component-generator` | Build a React, Vue or Svelte component |
| `/generate-unit-tests` | Write and run unit tests |
| `/e2e-test-writer` | Turn user stories into end-to-end tests |
| `/coverage-gap-finder` | Find untested paths |
| `/commit-message` | Write a conventional commit message |
| `/pr-description` | Write a PR title and description |
| `/repo-health-audit` | Check all your GitHub repos |
| `/status-dashboard` | Refresh STATUS.md with live GitHub data |
| `/readme-generator` | Write a README from the repo |
| `/api-docs-generator` | Write OpenAPI docs from code |
| `/docstring-writer` | Add doc comments where they help |
| `/changelog-writer` | Write a changelog from commits |
| `/framework-migration` | Move to a new major version or framework |
| `/upgrade-dependencies` | Upgrade dependencies with tests |
| `/js-to-ts` | Migrate JavaScript to TypeScript |
| `/class-to-hooks` | Convert React classes to hooks |
| `/cjs-to-esm` | Convert CommonJS to ES modules |
| `/secret-scanner` | Find hardcoded secrets |
| `/owasp-audit` | Check against the OWASP Top 10 |
| `/input-validation` | Add input validation to endpoints |
| `/dockerfile-generator` | Write a multi-stage Dockerfile |
| `/ci-cd-pipeline` | Write a CI/CD pipeline |
| `/monitoring-setup` | Add health checks, metrics and alerts |
| `/background-deploy-monitor` | Watch a deploy while you go on working |

---

## Subagents

Copy to `.claude/agents/` for specialized delegation.

```bash
mkdir -p .claude/agents
cp subagents/researcher.md .claude/agents/
```

| Agent | Specialty |
|-------|----------|
| Researcher | Explore codebase, find patterns, report |
| Test Runner | Run tests, fix failures, report results |
| Code Reviewer | Thorough review: bugs, style, security, perf |
| Frontend Dev | React/Vue/CSS specialist |
| Backend Dev | API, database, auth specialist |
| DevOps Engineer | CI/CD, Docker, cloud infrastructure |
| Security Analyst | Vulnerability detection, remediation |
| Tech Writer | Documentation, README, API docs |
| Database Architect | Schema design, migrations, queries |

---

## Hooks

Copy to `.claude/hooks/` and configure in `.claude/settings.json`.

```bash
mkdir -p .claude/hooks
cp hooks/*.sh .claude/hooks/
chmod +x .claude/hooks/*.sh
```

| Hook | Event | Purpose |
|------|-------|---------|
| `pre-commit-lint.sh` | Before commit | Lint staged files, block on errors |
| `post-edit-format.sh` | After file edit | Auto-format edited files |
| `pre-push-test.sh` | Before push | Run tests, block on failures |
| `notification.sh` | Task complete | Desktop notification |
| `block-dangerous-commands.sh` | Before any Bash command | Block `rm -rf /`, force push, `curl \| sh`, `DROP TABLE` |
| `secret-scan.sh` | Before Edit / Write | Block writing an API key, token or private key to a file |

Settings config: see [settings-hook-examples.json](hooks/settings-hook-examples.json)

---

## Convention Skills

Copy to `.claude/skills/` to teach the agent how code should look.

```bash
mkdir -p .claude/skills
cp -r skills/react-patterns .claude/skills/
```

| Skill | Domain |
|-------|--------|
| `react-patterns/` | Components, hooks, state, performance, a11y |
| `api-design/` | REST conventions, status codes, pagination |
| `git-workflow/` | Branch naming, commits, PRs, merge strategy |
| `testing-strategy/` | Test types, structure, mocking, coverage |
| `typescript-strict/` | Strict config, type patterns, error handling |

---

## MCP Configs

Add to `.mcp.json` in your project root, under `mcpServers`.

| Server | Service |
|--------|---------|
| `github` | GitHub issues, PRs, repos |
| `filesystem` | Enhanced file operations |
| `postgres` | Read-only PostgreSQL queries and index tuning |
| `memory` | Persistent knowledge graph |
| `context7` | Library documentation lookup |

---

## Workflows

Reference guides for end-to-end development scenarios.

| Workflow | Scenario |
|----------|----------|
| [New Feature](workflows/new-feature.md) | Plan -> implement -> test -> PR |
| [Bug Fix](workflows/bug-fix.md) | Reproduce -> isolate -> fix -> test -> commit |
| [Code Migration](workflows/code-migration.md) | Audit -> plan -> migrate -> test -> validate |
| [PR Review](workflows/pr-review-cycle.md) | Review -> request changes -> iterate -> approve |
| [Project Setup](workflows/project-setup.md) | AGENTS.md -> task skills -> hooks -> MCP -> convention skills |

---

## AGENTS.md Templates

Copy to your project root as `AGENTS.md`. For Claude Code, see [which file name](agents-md/README.md#which-file-name).

| Template | Best For |
|----------|----------|
| [Starter](agents-md/starter.md) | Solo projects, ~60 lines |
| [Team Project](agents-md/team-project.md) | Team conventions, ~180 lines |
| [Monorepo](agents-md/monorepo.md) | Multi-package workspaces, ~210 lines |
