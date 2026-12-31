---
name: status-dashboard
description: >-
  Refresh a STATUS.md file with live GitHub data on open pull requests, CI and security alerts, without touching the notes written by hand. Use it at the start of a work session across several repos; when a team keeps one page that says what is open and what is broken; after a round of merges, when the written status no longer matches GitHub.
---

<!-- Generated from recipes/git/status-dashboard.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Status Dashboard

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

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/git/status-dashboard.md
