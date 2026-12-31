# Workflow: Project Setup

> Set up a coding agent for a new project: write AGENTS.md, add task skills, configure hooks, and add MCP servers.

Run this workflow once when you start using an agent on a project. It takes about 15 minutes, and after it the agent knows your stack, your commands and your rules.

The paths and config files below are Claude Code's. Steps 1, 2 and 5 are the same in every agent apart from the folder name. For the rest, see [What Works Where](../README.md#what-works-where).

---

## Overview

| Phase | What You Set Up | Time |
|-------|----------------|------|
| 1. AGENTS.md | Project context and conventions | 5 min |
| 2. Task skills | Reusable tasks you call by name | 3 min |
| 3. Hooks | Automated linting, formatting, testing | 3 min |
| 4. MCP Servers | External tool integrations | 2 min |
| 5. Convention skills | How code should look in one area | 2 min |

---

## Step 1: Create AGENTS.md

`AGENTS.md` is your project's instruction manual for agents. It holds your tech stack, conventions, and how to work in your codebase. Most agents read this file name. For Claude Code, see [which file name](../agents-md/README.md#which-file-name).

**Prompt**:
```
Analyze this project and help me create an AGENTS.md file. Examine:
1. The tech stack (languages, frameworks, major dependencies)
2. Project structure (how code is organized)
3. Build and test commands
4. Existing conventions (naming, patterns, architecture)
5. CI/CD setup

Then write an AGENTS.md with only what the code does not show by itself.
```

**Or start from a template**:

| Template | Best For | Link |
|----------|----------|------|
| Starter | Solo projects, quick setup | [starter.md](../agents-md/starter.md) |
| Team Project | Team conventions, CI/CD | [team-project.md](../agents-md/team-project.md) |
| Monorepo | Multi-package workspaces | [monorepo.md](../agents-md/monorepo.md) |

```bash
# Copy a template and customize it
cp agent-recipes/agents-md/starter.md AGENTS.md
```

**Placement**:
- `AGENTS.md` in the repo root -- loaded for every session
- `some-dir/AGENTS.md` -- loaded when working in that directory

---

## Step 2: Add Task Skills

A task skill is a reusable prompt you call with `/skill-name`, or that the agent loads when your request fits its description. Take the ones you will use.

**One line**, which asks for the agent and copies the files into the right folder:
```bash
npx skills add Sagargupta16/agent-recipes --skill pr-review generate-unit-tests commit-message pr-description
```

**Manual setup**:
```bash
# Create the skills directory
mkdir -p .claude/skills

# Copy the skills you want
cp -r agent-recipes/skills/pr-review .claude/skills/
cp -r agent-recipes/skills/generate-unit-tests .claude/skills/
cp -r agent-recipes/skills/commit-message .claude/skills/
cp -r agent-recipes/skills/pr-description .claude/skills/
```

**Good ones to start with**:

| Skill | Why |
|-------|-----|
| `/pr-review` | Catch bugs before committing |
| `/commit-message` | Consistent commit messages |
| `/generate-unit-tests` | Fast test generation |
| `/pr-description` | Save time on PR write-ups |

---

## Step 3: Configure Hooks

Hooks automate quality checks -- linting before commits, formatting after edits, testing before pushes.

**Prompt**:
```
Set up Claude Code hooks for this project:
1. Pre-commit: run the linter on staged files
2. Post-edit: auto-format files after Claude edits them
3. Pre-push: run the test suite before pushing

Detect which linter, formatter, and test runner this project uses,
then configure the hooks in .claude/settings.json.
```

**Manual setup**:
```bash
# Copy hook scripts
mkdir -p .claude/hooks
cp agent-recipes/hooks/pre-commit-lint.sh .claude/hooks/
cp agent-recipes/hooks/post-edit-format.sh .claude/hooks/
cp agent-recipes/hooks/pre-push-test.sh .claude/hooks/
cp agent-recipes/hooks/notification.sh .claude/hooks/
chmod +x .claude/hooks/*.sh

# Create settings.json with hook config
# (see hooks/settings-hook-examples.json for the full config)
```

Then add hook configuration to `.claude/settings.json`:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "if": "Bash(git commit *)",
            "command": "bash .claude/hooks/pre-commit-lint.sh"
          },
          {
            "type": "command",
            "if": "Bash(git push *)",
            "command": "bash .claude/hooks/pre-push-test.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/post-edit-format.sh"
          }
        ]
      }
    ],
    "Notification": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/notification.sh"
          }
        ]
      }
    ]
  }
}
```

The matcher matches the **tool name** (`Bash`, `Edit|Write`), not a git subcommand. The per-handler `if` field narrows a Bash hook to one command with permission-rule syntax.

---

## Step 4: Add MCP Servers

MCP servers give Claude access to external tools -- GitHub, databases, documentation.

**Prompt**:
```
Set up MCP servers for this project. I want:
- GitHub integration (for issues and PRs)
- Memory (for persistent context across sessions)
- [Context7 / PostgreSQL / other based on your stack]

Create the .mcp.json configuration file.
```

**Manual setup**:
```bash
# Create .mcp.json in the project root
cat > .mcp.json << 'EOF'
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
EOF
```

`type` is required on any entry that has a `url`: Claude Code reads a `url` entry with no `type` as a stdio server and skips it.

**Which servers to add**:

| Server | Add If You... |
|--------|---------------|
| GitHub | Use GitHub for code hosting |
| Memory | Want Claude to remember context across sessions |
| PostgreSQL | Have a database Claude should query |
| Context7 | Work with libraries Claude needs docs for |
| Filesystem | Need enhanced file operations |

---

## Step 5: Add Convention Skills

Convention skills teach the agent how your code should look, without repeating it every session.

**Prompt**:
```
Set up skills for this project based on our tech stack:
- If we use React: add the react-patterns skill
- If we use TypeScript: add the typescript-strict skill
- Add the testing-strategy skill
- Add the git-workflow skill
```

**Manual setup**:
```bash
# Copy relevant skills
mkdir -p .claude/skills
cp -r agent-recipes/skills/git-workflow .claude/skills/
cp -r agent-recipes/skills/testing-strategy .claude/skills/

# Add tech-specific skills
cp -r agent-recipes/skills/react-patterns .claude/skills/       # if React
cp -r agent-recipes/skills/typescript-strict .claude/skills/    # if TypeScript
cp -r agent-recipes/skills/api-design .claude/skills/           # if building APIs
```

---

## Final Structure

After setup, your project should have:

```
project-root/
  AGENTS.md                          # Project context
  .mcp.json                          # MCP server configs
  .claude/
    settings.json                    # Hook configurations
    hooks/
      pre-commit-lint.sh
      post-edit-format.sh
      pre-push-test.sh
      notification.sh
    skills/
      pr-review/SKILL.md
      commit-message/SKILL.md
      generate-unit-tests/SKILL.md
      pr-description/SKILL.md
      git-workflow/SKILL.md
      testing-strategy/SKILL.md
      react-patterns/SKILL.md        # if applicable
      typescript-strict/SKILL.md     # if applicable
```

---

## Verification

Test that everything works:

```
1. Ask Claude to make a small edit -> post-edit format hook should run
2. Ask Claude to commit -> pre-commit lint hook should run
3. Run /pr-review -> it should name the changes it reviews
4. Run /generate-unit-tests on a file -> it should write and run tests
5. Ask about your stack -> the answer should come from AGENTS.md
```

---

## Checklist

- [ ] AGENTS.md created with accurate project info
- [ ] Task skills copied to `.claude/skills/`
- [ ] Hooks configured in `.claude/settings.json`
- [ ] MCP servers added to `.mcp.json`
- [ ] Convention skills added for your tech stack
- [ ] All hook scripts are executable (`chmod +x`)
- [ ] `.mcp.json` is in `.gitignore` (if it contains secrets)
- [ ] Everything verified with a quick test
