# Framework Migration

> Move a project to a new major version or to another framework, from an audit of what breaks to a plan you approve and steps that keep it running.

## When to Use

- When you move to a new major version of a framework, runtime or build tool
- When you replace one library with another across the whole codebase
- When you need to know the size of a migration before you decide on it

## The Prompt

```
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
```

## Example

### Input

"Express 4 to 5. Tell me first how big it is." A Node service with 34 routes and 187 tests.

### Output

```
Express 4.21.2 -> 5.1.0. Baseline: 187 tests passing.
Guide: https://expressjs.com/en/guide/migrating-5/

| Breaking change that applies here          | Files | Effort |
|--------------------------------------------|-------|--------|
| app.del() is gone, use app.delete()        | 1     | small  |
| req.param() is gone                        | 4     | small  |
| Path "*" needs a name, such as "/*splat"   | 2     | small  |
| Rejected promises reach the error handler  | 11    | medium |
| req.query is read-only                     | 1     | medium |

Does not apply: res.sendfile, res.json(obj, status), app.param(fn).

Could stop us: nothing. The three middleware packages in use accept Express 5.

No error, but different: 11 handlers now send a 500 through our error handler
where the request used to hang. That is better, but the error handler has to
log it, and today it does not.

Recommendation: do it now, in 5 steps. Four of them work on Express 4 already,
so only the last one is the switch.

Plan
1. Replace app.del() and req.param() (5 files, works on 4)
2. Name the two "*" paths, tested on both versions
3. Stop writing to req.query in middleware/paging.ts
4. Make the error handler log rejected promises, with a test
5. Bump to 5.1.0 together with its types

Shall I start?
```

## Customization Tips

- **For an estimate only**, add: "Stop after the audit. Do not change anything."
- **To replace a library**, add: "Put a thin wrapper around the old library first, move all callers to it, then change what is behind it."
- **For a large codebase**, add: "Migrate one folder per run, and keep a list of finished folders in MIGRATION.md."
- **For minor and patch versions**, use [Dependency Upgrade](upgrade-dependencies.md), which tests one package at a time.
- **For JavaScript projects** there are focused recipes: [JavaScript to TypeScript](js-to-ts.md), [Class Components to Hooks](class-to-hooks.md) and [CommonJS to ESM](cjs-to-esm.md).

## Tags

`migration` `upgrade` `frameworks` `dependencies` `planning`
