# Subagent Recipes

Subagents are specialized AI personas that the main agent can delegate to. The files here are in Claude Code's format and live in `.claude/agents/`; [other agents](#other-agents) are below. Each subagent has a scoped set of tools, a focused persona, and a well-defined output format -- making them predictable, safe, and efficient.

## What Are Subagents?

A subagent is a markdown file with YAML frontmatter. Only `name` and `description` are required; everything else is optional.

| Field | Required | What it does |
|-------|:--------:|--------------|
| `name` | Yes | Identifier used to invoke the agent. Lowercase and hyphens, no `:` |
| `description` | Yes | When the orchestrator should delegate to this agent |
| `tools` | No | Allowlist of tools, as a **comma-separated string**. Omit it and the agent inherits every tool available to subagents |
| `disallowedTools` | No | Denylist, removed from the inherited or specified list |
| `model` | No | `haiku` for fast/cheap, `sonnet` for balanced, `opus` for complex reasoning, or `inherit` |
| `permissionMode` | No | `default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, or `plan` |
| `skills` | No | Skills to preload into the agent's context at startup (YAML list) |
| `effort` | No | `low`, `medium`, `high`, `xhigh`, or `max` for this agent |
| `color` | No | Display color in the task list and transcript |

Two things to get right, because both fail quietly:

- The allowlist field is **`tools`**, not `allowed-tools`. `allowed-tools` is skill frontmatter; in a subagent file it is an unrecognized key, so the agent silently inherits every tool, including `Edit` and `Write`.
- `tools` and `disallowedTools` take a comma-separated string (`tools: Read, Glob, Grep`), not a YAML list. Skip a `description` and Claude Code skips the file, logging the reason only under `--debug`.

The main Claude Code session acts as an orchestrator, routing tasks to the right subagent based on the description field.

## Installation

Copy any `.md` file from this directory into your project:

```bash
mkdir -p .claude/agents
cp subagents/researcher.md .claude/agents/
cp subagents/code-reviewer.md .claude/agents/
# ... or copy them all:
cp subagents/*.md .claude/agents/
```

Then remove the README so it does not get picked up as an agent:

```bash
rm .claude/agents/README.md
```

### Other agents

From each tool's own documentation, read on 2026-12-31 and not tried here:

- **Grok Build (Cursor)** reads `.cursor/agents/` and also `.claude/agents/`.
- **GitHub Copilot** reads `.github/agents/`. It accepts the same `tools` string.
- **Codex** keeps subagents as TOML in `.codex/agents/`. Put `name` and `description` there and the text below the frontmatter into `developer_instructions`.

The `model` line names a Claude model. Remove it in an agent that runs on another one.

## Subagent Index

| File | Name | Model | Tools | Purpose |
|------|------|-------|-------|---------|
| `researcher.md` | researcher | haiku | Read, Glob, Grep | Explore codebase, find patterns, locate files |
| `test-runner.md` | test-runner | sonnet | Bash, Read, Edit | Run tests, analyze failures, fix broken tests |
| `code-reviewer.md` | code-reviewer | sonnet | Read, Glob, Grep | Deep code review with severity ratings |
| `frontend-dev.md` | frontend-dev | sonnet | Read, Edit, Write, Glob, Bash | React/Vue/CSS component specialist |
| `backend-dev.md` | backend-dev | sonnet | Read, Edit, Write, Glob, Bash | API, database, auth specialist |
| `devops-engineer.md` | devops-engineer | sonnet | Read, Edit, Write, Glob, Bash | CI/CD, Docker, Terraform, cloud infra |
| `security-analyst.md` | security-analyst | sonnet | Read, Glob, Grep | Security review, OWASP, secrets detection |
| `tech-writer.md` | tech-writer | haiku | Read, Write, Glob | Documentation, READMEs, API docs, changelogs |
| `database-architect.md` | database-architect | sonnet | Read, Edit, Write, Glob, Bash | Schema design, migrations, query optimization |

## Design Principles

1. **Least privilege** -- Each agent only gets the tools it needs. The three read-only agents (researcher, code-reviewer, security-analyst) set `tools: Read, Glob, Grep` and also `disallowedTools: Write, Edit`, so they cannot edit files even if the allowlist is later widened.
2. **Right-sized models** -- Use `haiku` for fast retrieval tasks, `sonnet` for coding and analysis, `opus` for complex architectural reasoning.
3. **Structured output** -- Every agent returns a predictable format so the orchestrator can parse and act on results.
4. **Single responsibility** -- Each agent does one category of work well rather than being a generalist.

## Customization

These are starting points. Adapt them to your stack:

- Change the `tools` list to match your project (e.g., add `WebFetch` for agents that need external docs)
- Adjust the model tier based on your cost/quality tradeoffs
- Add project-specific instructions (e.g., "We use Tailwind CSS" in the frontend-dev agent)
- Create new agents for your domain (e.g., `ml-engineer.md`, `mobile-dev.md`)
