# Agent Recipes

[![CI](https://github.com/Sagargupta16/agent-recipes/actions/workflows/ci.yml/badge.svg)](https://github.com/Sagargupta16/agent-recipes/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **66 copy-paste recipes** for AI coding agents. 32 of them are developer tasks that work in Claude Code, Codex, Grok Build (formerly Cursor), GitHub Copilot or any agent you can paste a prompt into. The rest set the agent up: subagents, hooks, convention skills, MCP servers, workflows and AGENTS.md templates.

<p>
<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="docs/readme/install-dark-phone.svg">
  <source media="(max-width: 1011px)" srcset="docs/readme/install-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/install-dark.svg">
  <img src="docs/readme/install-light.svg" width="880" alt="Left, a terminal: npx skills add Sagargupta16/agent-recipes lists the skills, commit-message and Claude Code are picked, and one skill is installed. Right, the agent: asked to write the commit message for this, it loads the commit-message skill and answers with fix(users): return no match when a user has no email, and the reason for the change.">
</picture>
</p>

```bash
npx skills add Sagargupta16/agent-recipes
```

It asks which recipes and which agents you want. After that you ask in your own words, and the agent loads the recipe that fits.

**[How it works](#how-it-works)** | **[Install for your agent](#install)** | **[Find a recipe](#task-recipes-32)** | **[Set up your agent](#agent-setup)** | **[Nothing happens?](TROUBLESHOOTING.md)**

---

## How It Works

<p>
<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="docs/readme/how-it-works-dark-phone.svg">
  <source media="(max-width: 1011px)" srcset="docs/readme/how-it-works-light-phone.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/readme/how-it-works-dark.svg">
  <img src="docs/readme/how-it-works-light.svg" width="880" alt="How a recipe reaches your agent. The Prompt in recipes/git/commit-message.md becomes the instructions of skills/commit-message/SKILL.md, under a name and a description. At the start the agent holds only the names and descriptions of its skills. When a request fits one, that skill's full instructions load and the commit message comes out. Works in Claude Code, Codex, Grok Build and Copilot.">
</picture>
</p>

1. **A recipe is one Markdown file.** It says when to use it and holds the prompt, a worked example and how to adapt it. Read it here before you install it.
2. **The same prompt is also a skill**: a folder with a `SKILL.md`, the format of [Agent Skills](https://agentskills.io). Installing copies that folder into your project.
3. **Your agent does the rest.** At the start it reads only the names and descriptions. When your request fits one, it loads that recipe in full and follows it.

A recipe you never use costs you its description and nothing more. [Where Each Recipe Plugs In](#where-each-recipe-plugs-in) shows the same for subagents, hooks and MCP servers.

---

## What Works Where

| Recipe type | Claude Code | Codex | Grok Build (Cursor) | GitHub Copilot | Other agents |
|-------------|-------------|-------|--------|----------------|--------------|
| [Task recipes](#task-recipes-32) and [convention skills](#convention-skills-5) | `.claude/skills/` | `.agents/skills/` | `.agents/skills/` or `.cursor/skills/` | `.agents/skills/` or `.github/skills/` | `npx skills add` knows many more; or paste the prompt |
| [AGENTS.md templates](#agentsmd-templates-3) | Yes, see [the note](agents-md/README.md#which-file-name) | Yes | Yes | Yes | Most agents read `AGENTS.md` |
| [Subagents](#subagents-9) | `.claude/agents/` | Other format (TOML) | `.cursor/agents/`, reads `.claude/agents/` too | `.github/agents/` | Paste the text as the role |
| [Hooks](#hooks-7) | `.claude/settings.json` | The command guard only, in `.codex/hooks.json` | Reads `.claude/settings.json` | Reads `.claude/settings.json` | No |
| [MCP configs](#mcp-configs-5) | `.mcp.json` | `config.toml`, other format | `mcp.json` | `.mcp.json` (Copilot CLI) | Same server, the agent's own file |

The Claude Code column is tested here, on every pull request where a script can do it. In Codex, the `commit-message` skill was run once from `.agents/skills/` (Codex 0.169.1, 2026-12-31): it loaded by itself and followed the recipe. Everything else in the other columns comes from each tool's own documentation, read on 2026-12-31: [Codex](https://learn.chatgpt.com/docs/build-skills), [Grok Build](https://docs.grok.com/build/agents-window/skills), [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills). Grok Build is the new name of Cursor, and its folders are still called `.cursor/`. If one is wrong, [open an issue](https://github.com/Sagargupta16/agent-recipes/issues).

---

## Install

### As skills, in any agent

Open your agent. Each command takes one recipe, `pr-review`, so you can try it. Leave out `--skill pr-review` to choose from the list.

<details open>
<summary><b>Claude Code</b></summary>

```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review -a claude-code
```

It lands in `.claude/skills/`. Then ask for it ("review my branch"), or call it by name: `/pr-review`.

</details>

<details>
<summary><b>Codex</b></summary>

```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review -a codex
```

It lands in `.agents/skills/`. Then ask for it ("review my branch"), or name it with a dollar sign: `$pr-review`.

</details>

<details>
<summary><b>Grok Build (formerly Cursor)</b></summary>

```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review -a grok
```

It lands in `.agents/skills/`. Then ask for it ("review my branch"), or type `/` in the chat and pick `pr-review`. The installer's own list still has both names, and both use this folder.

</details>

<details>
<summary><b>GitHub Copilot</b></summary>

```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review -a github-copilot
```

It lands in `.agents/skills/`. Then ask for it ("review my branch"), or put `/pr-review` in your prompt.

</details>

<details>
<summary><b>Another agent, or several at once</b></summary>

Leave out `-a` and pick from the list, or name them. The `skills` tool [knows more than 70 agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review -a claude-code codex
```

The files are stored once, and each agent that needs its own folder gets a link to them. Add `--copy` for separate copies.

</details>

<details>
<summary><b>See the list, update, remove</b></summary>

```bash
# What is in the repo
npx skills add Sagargupta16/agent-recipes --list

# What you have, newer versions, and out again
npx skills list
npx skills update
npx skills remove pr-review
```

</details>

If the agent does not list a new recipe, start a new session. How to call a recipe by name is from each tool's documentation, read on 2026-12-31: [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://learn.chatgpt.com/docs/build-skills), [Grok Build](https://docs.grok.com/build/agents-window/skills), [Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

### As Claude Code plugins

The repo is its own plugin marketplace. In Claude Code 2.1.275 or later, one line adds it and installs a plugin:

```text
/plugin install agent-recipes --marketplace Sagargupta16/agent-recipes
```

<details>
<summary>On an older version</summary>

```text
/plugin marketplace add Sagargupta16/agent-recipes
/plugin install agent-recipes@agent-recipes
```

</details>

<details>
<summary>The five plugins, and what to know before you install one</summary>

| Plugin | Installs | Know before you install |
|--------|----------|-------------------------|
| `agent-recipes` | The 32 [task recipes](#task-recipes-32), as `/agent-recipes:pr-review` and so on | Their descriptions add about 3,500 tokens to every session. If you need only a few, take those with `npx skills`. Three use the `gh` CLI: `multi-repo-pr-check`, `repo-health-audit`, `status-dashboard` |
| `recipe-agents` | The 9 [subagents](#subagents-9) | Generic, no stack assumptions |
| `recipe-skills` | The 5 [convention skills](#convention-skills-5) | Stack-specific: React, TypeScript, REST. Skip it if that is not your stack |
| `recipe-hooks` | Lint on `git commit`, tests on `git push`, format on edit, desktop notification | Needs `jq`. Blocks a commit or push when your own linter or test suite fails |
| `recipe-guards` | [Dangerous command guard](hooks/block-dangerous-commands.sh) and [secret scan](hooks/secret-scan.sh) | Needs `jq`. Safe to add to any project |

</details>

### As a plain prompt

Open a recipe, copy the fenced block under `## The Prompt` and paste it into the chat. On a command line, let the script take the block out, so the agent does not read the worked example as an instruction:

```bash
claude -p "$(bash scripts/extract-prompt.sh recipes/code-review/pr-review.md)"
codex exec "$(bash scripts/extract-prompt.sh recipes/code-review/pr-review.md)"
```

### By copying files

```bash
git clone https://github.com/Sagargupta16/agent-recipes.git

mkdir -p .claude/skills .claude/agents
cp -r agent-recipes/skills/pr-review .claude/skills/
cp agent-recipes/subagents/researcher.md .claude/agents/
```

For another agent, use its folder from [the table above](#what-works-where).

---

## Task Recipes (32)

One file per task: when to use it, the prompt, a worked example and how to adapt it. The prompt is the same in every agent. Open a group to see its recipes.

<details open>
<summary><b>Code Review</b>: pull requests, architecture, dependencies, performance</summary>

| Recipe | Description |
|--------|-------------|
| [PR Review](recipes/code-review/pr-review.md) | Review a pull request, a branch or your staged changes for bugs, security, performance and style |
| [Architecture Review](recipes/code-review/architecture-review.md) | High-level codebase architecture analysis and recommendations |
| [Dependency Audit](recipes/code-review/dependency-audit.md) | Check for outdated, vulnerable, or unnecessary dependencies |
| [Performance Review](recipes/code-review/performance-review.md) | Identify performance bottlenecks and optimization opportunities, backend and frontend |
| [Multi-Repo PR Check](recipes/code-review/multi-repo-pr-check.md) | Check all your open PRs across multiple repos in parallel |

</details>

<details>
<summary><b>Coding</b>: debugging, refactoring, API endpoints, UI components</summary>

| Recipe | Description |
|--------|-------------|
| [Root Cause Debug](recipes/coding/root-cause-debug.md) | Find the cause of a bug from evidence, fix it with the smallest change, prove it with a test |
| [Refactor](recipes/coding/refactor.md) | Restructure code in small steps, with a plan you approve and passing tests after each step |
| [API Endpoint Generator](recipes/coding/api-endpoint-generator.md) | Add REST endpoints in the style the project already uses, with validation and tests |
| [UI Component Generator](recipes/coding/ui-component-generator.md) | Build a React, Vue or Svelte component with every state, keyboard support and tests |

</details>

<details>
<summary><b>Testing</b>: unit tests, end-to-end tests, coverage gaps</summary>

| Recipe | Description |
|--------|-------------|
| [Generate Unit Tests](recipes/testing/generate-unit-tests.md) | Write unit tests for uncovered functions, run them, and report the bugs they find |
| [E2E Test Writer](recipes/testing/e2e-test-writer.md) | Generate end-to-end tests from user stories |
| [Coverage Gap Finder](recipes/testing/coverage-gap-finder.md) | Find untested code paths and edge cases |

</details>

<details>
<summary><b>Git and Repos</b>: commit messages, PR descriptions, repo health, status</summary>

| Recipe | Description |
|--------|-------------|
| [Commit Message](recipes/git/commit-message.md) | Write a conventional commit message from the staged changes, with the reason for the change |
| [PR Description](recipes/git/pr-description.md) | Write a pull request title and description from the branch diff, in the repo's own template |
| [Repo Health Audit](recipes/git/repo-health-audit.md) | Check every GitHub repo you own for failing CI, open alerts, missing files and staleness |
| [Status Dashboard](recipes/git/status-dashboard.md) | Refresh a STATUS.md with live GitHub data, without touching the notes written by hand |

</details>

<details>
<summary><b>Documentation</b>: README, API docs, doc comments, changelog</summary>

| Recipe | Description |
|--------|-------------|
| [README Generator](recipes/documentation/readme-generator.md) | Generate comprehensive README from repo analysis |
| [API Docs Generator](recipes/documentation/api-docs-generator.md) | Generate OpenAPI/Swagger docs from code |
| [Docstring Writer](recipes/documentation/docstring-writer.md) | Add doc comments to public functions and types, only where they tell the reader something |
| [Changelog Writer](recipes/documentation/changelog-writer.md) | Generate changelog from git commits |

</details>

<details>
<summary><b>Migrations</b>: frameworks, dependencies, TypeScript, hooks, ES modules</summary>

| Recipe | Description |
|--------|-------------|
| [Framework Migration](recipes/migrations/framework-migration.md) | Move a project to a new major version or another framework, in steps that keep it running |
| [Upgrade Dependencies](recipes/migrations/upgrade-dependencies.md) | Safely upgrade all project dependencies with automated testing |
| [JavaScript to TypeScript](recipes/migrations/js-to-ts.md) | Migrate JS files to TypeScript with proper types |
| [React Class to Hooks](recipes/migrations/class-to-hooks.md) | Convert React class components to functional + hooks |
| [CJS to ESM](recipes/migrations/cjs-to-esm.md) | Convert CommonJS requires to ES module imports |

</details>

<details>
<summary><b>Security</b>: secrets, OWASP Top 10, input validation</summary>

| Recipe | Description |
|--------|-------------|
| [Secret Scanner](recipes/security/secret-scanner.md) | Find hardcoded secrets, keys, and credentials |
| [OWASP Top 10 Audit](recipes/security/owasp-audit.md) | Check code against OWASP Top 10 vulnerabilities |
| [Input Validation](recipes/security/input-validation.md) | Add input validation and sanitization to API endpoints |

</details>

<details>
<summary><b>DevOps</b>: Dockerfiles, pipelines, monitoring, deploys</summary>

| Recipe | Description |
|--------|-------------|
| [Dockerfile Generator](recipes/devops/dockerfile-generator.md) | Generate optimized multi-stage Dockerfiles |
| [CI/CD Pipeline](recipes/devops/ci-cd-pipeline.md) | Generate GitHub Actions / GitLab CI from project analysis |
| [Monitoring Setup](recipes/devops/monitoring-setup.md) | Add health checks, metrics, and alerting |
| [Background Deploy Monitor](recipes/devops/background-deploy-monitor.md) | Monitor a deployment in the background while continuing other work |

</details>

### Chaining them

Each recipe does one thing. For a bigger job, run the first and hand its report to the second:

- [Coverage Gap Finder](recipes/testing/coverage-gap-finder.md), then [Generate Unit Tests](recipes/testing/generate-unit-tests.md) for the gaps it named
- [Secret Scanner](recipes/security/secret-scanner.md) first, then [OWASP Top 10 Audit](recipes/security/owasp-audit.md) on the rest
- [Dependency Audit](recipes/code-review/dependency-audit.md) for the licenses and the maintenance state, then [Upgrade Dependencies](recipes/migrations/upgrade-dependencies.md) to move the versions
- [Architecture Review](recipes/code-review/architecture-review.md) before any migration, so the code lands in the structure you want
- [Root Cause Debug](recipes/coding/root-cause-debug.md), then [Commit Message](recipes/git/commit-message.md) and [PR Description](recipes/git/pr-description.md)

---

## Agent Setup

These recipes change how the agent works. They are written in Claude Code's format. [What Works Where](#what-works-where) says what other agents can read.

### Subagents (9)

A subagent works in its own context with its own list of tools. Drop these into `.claude/agents/`.

<details>
<summary>Researcher, Test Runner, Code Reviewer, Frontend Dev, Backend Dev, DevOps Engineer, Security Analyst, Tech Writer, Database Architect</summary>

| Recipe | Specialty | Model | Link |
|--------|----------|:-----:|------|
| Researcher | Explore codebase, find patterns, report findings | haiku | [researcher.md](subagents/researcher.md) |
| Test Runner | Run tests, fix failures, report results | sonnet | [test-runner.md](subagents/test-runner.md) |
| Code Reviewer | Thorough review: bugs, style, security, perf | sonnet | [code-reviewer.md](subagents/code-reviewer.md) |
| Frontend Dev | React/Vue/CSS specialist | sonnet | [frontend-dev.md](subagents/frontend-dev.md) |
| Backend Dev | API, database, auth specialist | sonnet | [backend-dev.md](subagents/backend-dev.md) |
| DevOps Engineer | CI/CD, Docker, cloud infrastructure | sonnet | [devops-engineer.md](subagents/devops-engineer.md) |
| Security Analyst | Vulnerability detection and remediation | sonnet | [security-analyst.md](subagents/security-analyst.md) |
| Tech Writer | Documentation, README, API docs | haiku | [tech-writer.md](subagents/tech-writer.md) |
| Database Architect | Schema design, migrations, query optimization | sonnet | [database-architect.md](subagents/database-architect.md) |

</details>

### Hooks (7)

Scripts that run on an event, whether the model remembers them or not.

<details>
<summary>Pre-commit Lint, Post-edit Format, Pre-push Test, Notification, Dangerous Command Guard, Secret Scan, Settings Example</summary>

| Recipe | Trigger | What It Does | Link |
|--------|---------|-------------|------|
| Pre-commit Lint | Before `git commit` | Run linter and block if errors | [pre-commit-lint.sh](hooks/pre-commit-lint.sh) |
| Post-edit Format | After the agent edits a file | Auto-format with Prettier/Black | [post-edit-format.sh](hooks/post-edit-format.sh) |
| Pre-push Test | Before `git push` | Run test suite and block if failing | [pre-push-test.sh](hooks/pre-push-test.sh) |
| Notification | On task completion | Desktop notification when done | [notification.sh](hooks/notification.sh) |
| Dangerous Command Guard | Before any Bash command | Block `rm -rf /`, force push, `curl \| sh`, `DROP TABLE` | [block-dangerous-commands.sh](hooks/block-dangerous-commands.sh) |
| Secret Scan | Before the agent edits a file | Block writing an API key, token or private key | [secret-scan.sh](hooks/secret-scan.sh) |
| Settings Example | -- | Hook configuration for settings.json | [settings-hook-examples.json](hooks/settings-hook-examples.json) |

</details>

### Convention Skills (5)

Knowledge instead of a task: how code should look in one area. They load when the work touches that area.

<details>
<summary>React Patterns, API Design, Git Workflow, Testing Strategy, TypeScript Strict</summary>

| Recipe | Domain | Link |
|--------|--------|------|
| React Patterns | Component patterns, hooks, state management | [react-patterns/](skills/react-patterns/) |
| API Design | REST conventions, status codes, pagination | [api-design/](skills/api-design/) |
| Git Workflow | Branch naming, commit format, PR conventions | [git-workflow/](skills/git-workflow/) |
| Testing Strategy | What to test, how to structure tests | [testing-strategy/](skills/testing-strategy/) |
| TypeScript Strict | Strict mode patterns, type utilities | [typescript-strict/](skills/typescript-strict/) |

</details>

### MCP Configs (5)

Model Context Protocol servers. The servers work with any MCP client; the files are in the `.mcp.json` format.

<details>
<summary>GitHub, Filesystem, PostgreSQL, Memory, Context7</summary>

| Recipe | What It Connects | Link |
|--------|-----------------|------|
| GitHub | Issues, PRs, repos, actions | [github.json](mcp-configs/github.json) |
| Filesystem | Enhanced file operations | [filesystem.json](mcp-configs/filesystem.json) |
| PostgreSQL | Read-only queries, schema, query plans, index tuning | [postgres.json](mcp-configs/postgres.json) |
| Memory | Persistent knowledge graph | [memory.json](mcp-configs/memory.json) |
| Context7 | Library documentation lookup | [context7.json](mcp-configs/context7.json) |

</details>

### Workflows (5)

Guides that chain several recipes. The steps fit any agent; the permission modes they name are Claude Code's.

<details>
<summary>New Feature, Bug Fix, Code Migration, PR Review Cycle, Project Setup</summary>

| Recipe | Scenario | Link |
|--------|----------|------|
| New Feature | Plan, implement, test, PR - full cycle | [new-feature.md](workflows/new-feature.md) |
| Bug Fix | Reproduce, isolate, fix, verify, commit | [bug-fix.md](workflows/bug-fix.md) |
| Code Migration | Audit, plan, migrate, test, validate | [code-migration.md](workflows/code-migration.md) |
| PR Review Cycle | Review, request changes, iterate, approve | [pr-review-cycle.md](workflows/pr-review-cycle.md) |
| Project Setup | Set up an agent for a new project | [project-setup.md](workflows/project-setup.md) |

</details>

### AGENTS.md Templates (3)

`AGENTS.md` holds what an agent should know about your project. Copy one to the project root and fill it in.

<details>
<summary>Starter, Team Project, Monorepo</summary>

| Recipe | Best For | Link |
|--------|----------|------|
| Starter | Solo projects, quick setup | [starter.md](agents-md/starter.md) |
| Team Project | Team conventions, CI/CD | [team-project.md](agents-md/team-project.md) |
| Monorepo | Multi-package workspaces | [monorepo.md](agents-md/monorepo.md) |

</details>

---

## Where Each Recipe Plugs In

Each type acts at another point of a session. Knowing which one acts when is most of the work when something stays silent.

```mermaid
flowchart TD
    subgraph start["Session start"]
        AM[AGENTS.md] --> CTX[Session context]
        SD[Skill names and descriptions] --> CTX
        MCP[MCP servers] --> TOOLS[Extra tools]
    end
    U[You ask for something<br/>or type /skill-name] --> LOOP((Agent loop))
    CTX --> LOOP
    TOOLS --> LOOP
    LOOP -- request fits a description --> SK[Task recipe or<br/>convention skill]
    SK --> LOOP
    LOOP -- delegates --> AG[Subagent<br/>own context, own tools]
    AG --> LOOP
    LOOP -- tool call --> PRE{PreToolUse hook}
    PRE -- exit 2 blocks --> LOOP
    PRE -- allowed --> RUN[Bash / Edit / Write]
    RUN --> POST[PostToolUse hook<br/>format the edited file]
    POST --> LOOP
    LOOP -- waiting on you --> NOTE[Notification hook]
```

| Recipe type | Loaded | What it controls |
|-------------|--------|------------------|
| AGENTS.md | Every session start | Project facts and rules the agent always sees |
| MCP config | Session start, one process or remote endpoint per server | Extra tools (GitHub, Postgres, docs lookup) |
| Task recipe or convention skill | Description at start, body only when the task fits or you type its name | A task or a convention without paying for it on every turn |
| Subagent | When the main loop delegates | A separate context window with its own tool list |
| Hook | On an event (`PreToolUse`, `PostToolUse`, `Notification`, `Stop`) | Checks that do not depend on the model remembering |
| Workflow | Read by you | Which of the above to chain, and in which order |

See the [cheatsheet](cheatsheet.md) for a one-page summary.

---

## How the Recipes Are Checked

Every pull request runs these checks:

- **Format**: each task recipe has the same sections in the same order and a row in this file. Subagent, skill and hook config fields are the ones the tools read.
- **Skills**: `skills/` matches `recipes/`, and names and lengths stay inside the [Agent Skills spec](https://agentskills.io/specification).
- **Hooks**: [scripts/test-hooks.sh](scripts/test-hooks.sh) sends payloads to every hook and checks the exit code and the message. 77 checks, on Ubuntu, macOS and Windows.
- **Numbers and links**: the counts on this page match the files, and links answer.
- **Plugins**: `marketplace.json` matches the files and passes `claude plugin validate --strict`.

Whether a prompt gives good results is checked by people: [CONTRIBUTING.md](CONTRIBUTING.md) asks for a run in a real agent.

Run the checks yourself:

```bash
bash scripts/validate-recipes.sh
bash scripts/test-hooks.sh
```

---

## Moved From claude-code-recipes or agent-recipes

This repo is both of them, joined in 2.0.0. The recipes and skills of `agent-recipes` kept their paths and names. The slash commands of `claude-code-recipes` became task recipes, so they work outside Claude Code too, and some have a new name. [CHANGELOG.md](CHANGELOG.md) has the full list.

---

## Contributing

Recipes are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) has the format for each type and the checks to run. For an idea without the time to write it, use the [recipe request form](https://github.com/Sagargupta16/agent-recipes/issues/new?template=recipe-request.yml); [open requests](https://github.com/Sagargupta16/agent-recipes/issues) are free to take.

---

## Related

| Repo | What It Is | Why You'd Want It |
|------|-----------|-------------------|
| [claude-cost-optimizer](https://github.com/Sagargupta16/claude-cost-optimizer) | Strategies, benchmarks, copy-paste configs, and interactive tools for cutting Claude Code costs | Once the recipes here are installed, this is how you keep the bill down |
| [claude-skills](https://github.com/Sagargupta16/claude-skills) | Custom Claude Code plugin marketplace with skills for FARM stack, open source contributions, repo maintenance, and portfolio management | Bigger skills with scripts, each as its own plugin |
| [awesome-mcp-servers](https://github.com/Sagargupta16/awesome-mcp-servers) | A curated list of MCP (Model Context Protocol) servers, tools, frameworks, and resources | Where to look when the five [MCP configs](mcp-configs/) here are not the server you need |
| [ai-git-hooks](https://github.com/Sagargupta16/ai-git-hooks) | AI-powered git hooks - auto-review diffs, generate commit messages, scan for secrets. Supports Claude, OpenAI, and Ollama | Runs in git itself, where the [hooks](hooks/) here run in the agent |
| [skillcheck](https://github.com/Sagargupta16/skillcheck) | Conformance suite for Agent Skills: lint SKILL.md against the spec, run against real agent runtimes, publish a compatibility matrix | Check a SKILL.md you write yourself |
| [craftsmanship](https://github.com/Sagargupta16/craftsmanship) | Skills that encode engineering discipline -- plan, guard, verify, review, audit, ship | Process skills, where the ones here are single tasks |
| [mcp-toolkit](https://github.com/Sagargupta16/mcp-toolkit) | TypeScript middleware toolkit for MCP servers - authentication, caching, rate limiting, CORS, logging (beta) | For when you move from configuring MCP servers to writing one |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | Best practices documentation | Third-party reading on how to use Claude Code well |

---

## License

[MIT](LICENSE) - use these recipes however you want.
