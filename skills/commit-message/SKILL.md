---
name: commit-message
description: >-
  Write a conventional commit message from the staged changes, with the reason for the change, and commit only when asked. Use it after staging a change, when you want a message that says why and not only what; when a repo follows Conventional Commits and its release tool reads them; when one staged change touches several places and the right type or scope is not obvious.
---

<!-- Generated from recipes/git/commit-message.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Commit Message

Write a conventional commit message for the changes that are staged right now.

## 1. READ THE CHANGE

Run `git diff --cached --stat` and `git diff --cached`. If nothing is staged, say so, name the files that `git status --short` shows as changed, and stop. Do not stage anything yourself.

Then run `git log --oneline -15` and note how this repo writes its messages: its types, its scopes, upper or lower case. Follow that style where it differs from the rules below. A log with fewer than five commits shows no style yet, so use the rules.

## 2. PICK THE TYPE

- feat: something a user or caller can now do
- fix: something that was broken now works
- refactor: the structure changed and the behavior did not
- perf: the same behavior, faster or smaller
- test: tests only
- docs: documentation only
- style: formatting only
- build, ci, chore: dependencies, pipelines, tooling
- revert: takes back an earlier commit

If the diff holds two unrelated changes, say so and propose how to split it into two commits before you write a message for either. If it is one change with side effects, take the type of the main one.

## 3. WRITE IT

Subject: `type(scope): description`
- the scope is the package, module or component that changed; leave it out when the change is project-wide
- imperative mood ("add", not "added"), lowercase after the colon, no period at the end, at most 72 characters
- specific: "fix null check" is too vague, "fix crash in user lookup when email is missing" is not

Body, only when the subject cannot carry it: why the change was made, a decision a reader would question, and what a caller has to do. The diff already shows what changed, so do not list files. Start a breaking change with `BREAKING CHANGE:`.

Footer: `Closes #N` only when the branch name, the diff or I name that issue. Never guess an issue number.

## 4. HAND IT OVER

Print the message in one code block, then the exact `git commit` command for it, with one `-m` per paragraph. When the message holds a quote, a backtick or a dollar sign, the shell can change it: write the message to a file outside the repo and use `git commit -F <file>`. Run the command only if I asked you to commit.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/git/commit-message.md
