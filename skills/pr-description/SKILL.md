---
name: pr-description
description: >-
  Write a pull request title and description from the branch diff, using the repo's own template when it has one. Use it when a branch is ready and the pull request still needs a title and a body; when a reviewer has to understand a large or unfamiliar change quickly; when later pushes changed the scope and the description no longer matches the diff.
---

<!-- Generated from recipes/git/pr-description.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# PR Description

Write the title and the description of a pull request for the current branch.

## 1. FIND THE BASE

If a pull request for this branch already exists (`gh pr view --json baseRefName,url` on GitHub), use its base branch. Otherwise use the default branch of the remote (`git symbolic-ref refs/remotes/origin/HEAD`, or `git remote show origin`). In a repo without a remote, use `main` or `master`, whichever exists. Say which base you used.

When there is a remote, run `git fetch origin <name>` first and read `<base>` below as `origin/<name>`. A local copy of the base can be old, and then the diff shows other people's commits.

## 2. READ THE WHOLE CHANGE

- `git log --oneline <base>..HEAD` for the commits
- `git diff <base>...HEAD --stat` for the size and the files
- `git diff <base>...HEAD` for the change itself

If `git status --short` shows uncommitted work, say that it is not part of the description.

Look for a template: a file named `PULL_REQUEST_TEMPLATE.md` in upper or lower case, in `.github/`, in `docs/` or in the repo root, or a folder `.github/PULL_REQUEST_TEMPLATE/`. If there is one, fill in its sections instead of the ones in step 4. The rules at the end still apply.

## 3. WRITE THE TITLE

At most 72 characters, in the style of the last merged pull requests or commits. In a Conventional Commits repo that means `type: what the change does`. Describe the result and not the work: "feat: let users upload an avatar", not "feat: avatar changes".

## 4. WRITE THE DESCRIPTION

### Why
One to three sentences: the problem and what is different after this change. Link an issue only when a commit, the branch name or I name it.

### What changed
The changes a reviewer needs to know, grouped by purpose and not by file. Name new dependencies, configuration, environment variables and database migrations. Start a breaking change with **BREAKING:** and say what a caller has to do.

### How it was checked
What was run and what came out of it. If you did not see a test run, write "not run". Then the steps a reviewer can follow to see the change work.

### Look here first
The one or two places where a mistake would cost the most, each with its file and line. Leave this section out when there is no such place.

## RULES

- Every statement has to be visible in the diff or in a command output. Do not write that tests pass unless you saw them pass.
- Do not walk through the diff file by file.
- Print the title on its own line, then the description as Markdown inside one code block, so that it can be pasted as it is. Do not open or edit a pull request unless I ask for it.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/git/pr-description.md
