# Status Dashboard

> Refresh a STATUS.md file with live GitHub data on open pull requests, CI and security alerts, without touching the notes written by hand.

## When to Use

- At the start of a work session across several repos
- When a team keeps one page that says what is open and what is broken
- After a round of merges, when the written status no longer matches GitHub
- Prerequisites: the [GitHub CLI](https://cli.github.com/), signed in with `gh auth login`

## The Prompt

```
Refresh STATUS.md in the root of this repo with live data from GitHub.

If the file exists, read it first. Keep its structure, its headings and every note a person wrote, and replace only data. If it does not exist, create it with the sections of step 2.

Cover the repos that STATUS.md already names. For a new file, take the 10 repos with the newest push from: gh repo list --no-archived --source --limit 200 --json nameWithOwner,pushedAt

## 1. READ THE LIVE STATE

- My open pull requests: gh search prs --author=@me --state=open --limit 100 --json repository,title,number,url,createdAt
- For each one: gh pr view {number} --repo {owner}/{repo} --json isDraft,mergeable,mergeStateStatus,reviewDecision,statusCheckRollup
- Default branch of each covered repo: gh repo view {owner}/{repo} --json defaultBranchRef --jq .defaultBranchRef.name
- CI of each covered repo: gh workflow list --repo {owner}/{repo} --json id,name,state
  Then for each active workflow: gh run list --repo {owner}/{repo} --workflow {id} --branch {default_branch} --status completed --limit 1 --json conclusion,createdAt,databaseId
- Open alerts of each covered repo: gh api "repos/{owner}/{repo}/dependabot/alerts?state=open&per_page=100" --jq length

## 2. WRITE THE FILE

- Last updated: today's date
- Action items: what needs a person, the most urgent first
- Open pull requests: repo, number, title, CI, review, next action
- CI health: repo, newest result of each workflow on the default branch, date
- Security alerts: repo and number of open alerts

## RULES

- Write dates as YYYY-MM-DD, never "yesterday" or "last week".
- Write a number only when a command of this run returned it. When a call fails, keep the old value and add "(not refreshed: <reason>)".
- Keep a section you have no data for and say why it is empty.
- Do not commit or push. Leave the change in the working tree and finish with a list of what changed compared to the old file.
```

## Example

### Input

A `STATUS.md` from three weeks ago that names four repos, with a hand-written section "Waiting for legal".

### Output

```
STATUS.md is refreshed (4 repos, 6 open pull requests). Not committed.

What changed since 2026-10-29:
- Open pull requests: 9 -> 6. Merged: acme/api#210, acme/api#214, acme/cli#31.
- acme/api CI: passing -> failing since 2026-11-18 (workflow "test").
- acme/web alerts: 0 -> 2.
- New action item: acme/api#219 has an approval and green checks, ready to merge.

Kept as it was: the section "Waiting for legal".
Not refreshed: alerts of acme/infra (403, the token cannot read them).
```

## Customization Tips

- **For a daily run**, start your agent with this recipe from a scheduler and add: "If nothing changed, write only the date."
- **For a team page**, replace `--author=@me` with `--owner=<name>` and add: "Add a column with the author."
- **To add releases**, add: "For each repo, compare the newest tag with the newest release and list the ones with unreleased commits."
- **To look at pull requests only**, use [Multi-Repo PR Check](../code-review/multi-repo-pr-check.md), which reads the review comments as well.

## Tags

`github` `git` `automation` `monitoring` `project-management`
