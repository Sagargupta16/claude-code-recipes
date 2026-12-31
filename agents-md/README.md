# AGENTS.md Templates

> Guide to writing a good AGENTS.md, and ready-to-use templates for different project types.

[`AGENTS.md`](https://agents.md) tells an agent what your project is: the tech stack, conventions, commands, and how to work in your codebase. It is read at the start of every session, so it decides whether you get generic code or code that fits your project.

---

## Which File Name

Codex, Grok Build (Cursor), GitHub Copilot, Gemini CLI, Windsurf, Zed, Aider and many more read `AGENTS.md`.

Claude Code has its own name, `CLAUDE.md`. From version 2.1.277 it also reads `AGENTS.md`, but only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in that folder or above it ([docs](https://code.claude.com/docs/en/memory)). If you have one of those, or an older version, keep the text in `AGENTS.md` and make this the first line of `CLAUDE.md`:

```markdown
@AGENTS.md
```

Then every agent reads the same rules, and there is one file to keep up to date.

---

## How It Works

- The agent reads the file at the **start of every session**
- Place it in the **repo root** for project-wide context
- Place it in **subdirectories** for directory-specific context (e.g., `frontend/AGENTS.md`)
- Supports standard Markdown formatting

---

## Templates

| Template | Lines | Best For | Link |
|----------|:-----:|----------|------|
| Starter | ~60 | Solo projects, quick setup | [starter.md](starter.md) |
| Team Project | ~180 | Team conventions, CI/CD | [team-project.md](team-project.md) |
| Monorepo | ~210 | Multi-package workspaces | [monorepo.md](monorepo.md) |

### How to choose

- **Starter**: You work alone or want minimal setup. Copy, fill in the blanks, done.
- **Team Project**: You have a team with shared conventions, CI/CD, and a PR process.
- **Monorepo**: You have multiple packages/apps in one repository (e.g., Turborepo, Nx, Lerna).

---

## What to Include

A good AGENTS.md has these sections:

### 1. Project Overview (required)
What the project is and what it does. One paragraph is enough.

### 2. Tech Stack (required)
Languages, frameworks, and major dependencies. The agent uses this to choose the right patterns.

### 3. Commands (required)
How to build, test, lint, and run the project. The agent needs these to verify its work.

### 4. Project Structure (recommended)
Brief description of the directory layout. Helps the agent navigate the codebase.

### 5. Conventions (recommended)
Code style, naming rules, architecture patterns. The more specific, the better.

### 6. What to Avoid (recommended)
Anti-patterns, deprecated libraries, known pitfalls. Prevents common mistakes.

### 7. CI/CD and Deployment (optional)
How the project is tested and deployed. Useful for DevOps-related tasks.

---

## Writing Tips

### Be specific, not vague

```markdown
<!-- Bad -->
Follow best practices for React.

<!-- Good -->
Use functional components with TypeScript. Extract reusable logic into custom hooks
prefixed with `use`. State management: useState for local, Zustand for global.
```

### Include actual commands

```markdown
<!-- Bad -->
Run the tests before committing.

<!-- Good -->
Run tests: `npm test`
Run single test file: `npm test -- --grep "UserService"`
Run with coverage: `npm test -- --coverage`
```

### Specify what NOT to do

```markdown
<!-- Bad -->
(nothing about what to avoid)

<!-- Good -->
Do NOT:
- Use class components (always functional)
- Use `any` type in TypeScript (use `unknown` and narrow)
- Import from `lodash` directly (use `lodash-es` for tree-shaking)
- Put business logic in React components (use service layer)
```

### Keep it scannable

- Use headers, bullet points, and code blocks
- Front-load the most important information
- Keep it under 250 lines -- too long and the signal gets diluted. The templates here run 59 to 210 lines, and the two larger ones are meant to be trimmed to the sections you actually need

---

## Layered AGENTS.md

For large projects, use several files:

```
project-root/
  AGENTS.md              # Global: tech stack, conventions, commands
  frontend/
    AGENTS.md            # Frontend-specific: React patterns, component structure
  backend/
    AGENTS.md            # Backend-specific: API conventions, database patterns
  infrastructure/
    AGENTS.md            # Infra-specific: Terraform conventions, cloud setup
```

An agent reads the root file plus the ones on the way to the folder it works in. When two disagree, the closest one to the file wins.

---

## Maintenance

- **Review quarterly** -- update when your stack or conventions change
- **Add pain points** -- if the agent keeps making the same mistake, add a rule
- **Remove stale info** -- outdated conventions cause confusion
- **Version control it** -- AGENTS.md should be committed and reviewed like code
