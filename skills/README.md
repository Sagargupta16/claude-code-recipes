# Skills

> Two kinds of [Agent Skills](https://agentskills.io): 32 tasks, generated from the recipes, and 5 sets of conventions, written by hand.

A skill is a folder with a `SKILL.md`. An agent reads the `description` of every installed skill at the start, and the rest of the file only when your request fits it.

| Kind | Where it comes from | Example |
|------|---------------------|---------|
| Task skill | Generated from [recipes/](../recipes/) by `bash scripts/build-skills.sh`. Never edit these: change the recipe | [pr-review](pr-review/), [root-cause-debug](root-cause-debug/) |
| Convention skill | Written here by hand | The five [below](#convention-skills) |

The [task catalog](../README.md#task-recipes-32) lists all 32. The rest of this page is about convention skills.

---

## How Skills Work

1. You place a `SKILL.md` file in a subdirectory of the agent's skills folder, with a `description` in its frontmatter
2. The agent finds the skill when it works on a related task, by matching your request against that description
3. The skill content is loaded as additional context
4. The agent follows the conventions and patterns defined in the skill

Convention skills are passive: they give knowledge, not a task. They answer questions like:
- "How should I structure React components in this project?"
- "What git commit format does this team use?"
- "What testing patterns should I follow?"

---

## Convention Skills

| Skill | Domain | What It Covers |
|-------|--------|---------------|
| [React Patterns](react-patterns/) | Frontend | Components, hooks, state management, performance, a11y |
| [API Design](api-design/) | Backend | REST conventions, status codes, pagination, error handling |
| [Git Workflow](git-workflow/) | Process | Branch naming, commits, PRs, merge strategy |
| [Testing Strategy](testing-strategy/) | Quality | Test types, structure, mocking, coverage targets |
| [TypeScript Strict](typescript-strict/) | Language | Strict config, type patterns, error handling |

---

## Installation

### With the skills CLI

```bash
npx skills add Sagargupta16/agent-recipes --skill react-patterns
```

It asks which agents to install for and knows their folders. Leave out `--skill` to choose from all 37.

### By hand

```bash
mkdir -p .claude/skills
cp -r agent-recipes/skills/react-patterns .claude/skills/
```

| Agent | Project folder |
|-------|----------------|
| Claude Code | `.claude/skills/` |
| Codex | `.agents/skills/` |
| Grok Build (Cursor) | `.agents/skills/` or `.cursor/skills/` |
| GitHub Copilot | `.agents/skills/`, `.github/skills/` or `.claude/skills/` |

If you copy the whole folder, remove this README afterwards (`rm -f .claude/skills/README.md`). It is not a skill, and left there it shows up as one.

---

## Directory Structure

```
.claude/
  skills/
    react-patterns/
      SKILL.md          # The skill definition
    api-design/
      SKILL.md
    git-workflow/
      SKILL.md
    testing-strategy/
      SKILL.md
    typescript-strict/
      SKILL.md
```

---

## Writing Custom Skills

Create a new skill by adding a `SKILL.md` file in a subdirectory:

```
.claude/skills/your-skill-name/SKILL.md
```

### Guidelines

1. **Be specific**: Concrete rules work better than vague principles
2. **Include examples**: Show the right way and the wrong way
3. **Keep it focused**: One domain per skill (don't mix frontend and database conventions)
4. **Use imperative mood**: "Use functional components" not "Functional components are preferred"
5. **Add rationale**: Explain *why* a convention exists, not just *what* it is
6. **Stay under 350 lines**: Longer skills get diluted -- split them up instead. The five skills here run 203 to 328 lines

### Frontmatter

Every `SKILL.md` in this directory opens with YAML frontmatter, and yours should too:

```yaml
---
name: your-skill-name
description: What this skill covers and when to apply it
---
```

| Field | Required | What it does |
|-------|:--------:|--------------|
| `description` | Yes | Drives auto-triggering. This is the text the agent reads to decide whether the skill is relevant, so lead with the use case. Claude Code falls back to the first paragraph of the body without it; the Agent Skills spec requires it |
| `name` | Yes | The same as the directory name. Claude Code defaults to that; the Agent Skills spec requires it |
| `paths` | No | Claude Code only. Glob patterns that scope the skill, e.g. `*.ts, *.tsx`. With this set, Claude loads the skill automatically only when working on matching files |

The opening `---` has to be the file's **first line**. Put anything above it and Claude Code treats the whole file, `---` markers included, as skill content and reads no fields at all.

### Template

```markdown
---
name: your-skill-name
description: What this skill covers and when to apply it
---

# Skill Name

> One-line description of what this skill covers.

## Rules

1. First convention -- with brief rationale
2. Second convention -- with brief rationale

## Patterns

### Pattern Name

Description of when to use this pattern.

```language
// Good
code example

// Bad
code example
```

## Anti-patterns

- Thing to avoid -- why it's problematic
```

---

## Tips

- Skills stack: you can have multiple skills active at once
- Project-specific skills override general ones if they conflict
- Review skills periodically -- update them as your conventions evolve
- Skills work best when they match the technology you actually use
- If a skill never seems to load, the `description` is usually the problem: it has to describe the trigger, not just the topic. Run `claude --debug` to see what Claude Code did with the file
