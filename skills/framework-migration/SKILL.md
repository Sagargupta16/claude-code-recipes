---
name: framework-migration
description: >-
  Move a project to a new major version or to another framework, from an audit of what breaks to a plan you approve and steps that keep it running. Use it when you move to a new major version of a framework, runtime or build tool; when you replace one library with another across the whole codebase; when you need to know the size of a migration before you decide on it.
---

<!-- Generated from recipes/migrations/framework-migration.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Framework Migration

Migrate this project from the version or framework it uses to the one I name.

## 1. AUDIT

- Read the current version from the lockfile and not from memory, and check that the target version exists.
- Read the official migration guide of the target version. For several major versions in between, read each one. Give me the links. If you cannot open them, say so, and mark every breaking change that comes from memory as "to verify".
- Search the code for each breaking change and count the files. Leave out changes that do not touch this project.
- List plugins, types and tools that have to move too, and the ones that do not support the target yet. One of those can stop the whole migration.
- Run the build and the tests now, and write down the result as the baseline.

Report the audit: from and to, files affected, each breaking change with its number of files and its effort, packages to update, and what could stop us. End with your recommendation: do it now, do it in parts, or wait, and why.

## 2. PLAN

Numbered steps, each small enough to review and to revert by itself. After every step the project builds and the tests pass, or the plan says which step gets them back.

The usual order: everything the old version already allows (replace deprecated calls first), then the official codemod if there is one, then the version bump with its config, then what is left by hand, one API at a time, then the removal of helpers that were only needed on the way.

When old and new can run side by side, prefer that over one large switch.

Show me the plan and wait for my answer.

## 3. DO IT

For each step: make the change, build, run the tests, and tell me the result in one line. One commit per step, if I asked for commits.

- Red: find the cause before you go on. Do not skip a test, loosen a type or pin an old package to get past it without telling me.
- After a codemod, read its diff. It handles the common case and leaves the rest.
- Behavior can change with no error at all: defaults, order, timing, rounding. For each such change in the guide, check the places where this project depends on it.

## 4. FINISH

- Search for what is left of the old version: imports, config keys, package names, docs, CI files.
- Build the production version, start it and use the main feature once.
- Compare with the baseline: tests, build time, bundle or image size.

Report: steps done, files changed, tests before and after, what still has to be done by hand, and how to go back.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/migrations/framework-migration.md
