---
name: repo-health-audit
description: >-
  Check every GitHub repo you own for failing CI, open security alerts, missing files and staleness, and rank what needs work first. Use it when you own more repos than you can open one by one; before you archive old projects or hand them over; as a monthly check on alerts, licenses and dead pipelines.
---

<!-- Generated from recipes/git/repo-health-audit.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Repo Health Audit

Audit every GitHub repository I own and tell me what needs work first. This is read-only: do not open pull requests, change settings, dismiss alerts or push anything.

## 1. LIST THE REPOS

Run: gh repo list --no-archived --source --limit 1000 --json nameWithOwner,visibility,pushedAt,licenseInfo,defaultBranchRef

Forks and archived repos are left out. Cover public repos only, unless I asked for the private ones too. Print how many repos you will check before you start.

## 2. CHECK EACH REPO

The calls are independent and read-only, so run them for several repos at a time.

- CI: gh workflow list --repo {owner}/{repo} --json id,name,state
  Then for each active workflow: gh run list --repo {owner}/{repo} --workflow {id} --branch {default_branch} --status completed --limit 1 --json conclusion,createdAt,databaseId
  A repo without workflows is "none" and not "failing". A workflow that never ran on that branch does not count.
- Security: gh api "repos/{owner}/{repo}/dependabot/alerts?state=open&per_page=100" --jq "[.[].security_advisory.severity]"
- Files: gh api repos/{owner}/{repo}/contents --jq "[.[].name]"
  Look for README, LICENSE and .gitignore.
- Pull requests: gh pr list --repo {owner}/{repo} --limit 100 --json number,title,author,createdAt
  Count the ones opened by dependabot or renovate, and note the ones from other people.
- Issues: gh issue list --repo {owner}/{repo} --limit 100 --json number,author
  Note the ones from other people.
- Staleness: the pushedAt date from step 1.

When a call answers 403 or 404, write "not readable" for that check and go on. Do not guess. Alerts that are switched off are not the same as no alerts.

## 3. REPORT

First one table with every repo, the worst first:

| Repo | Last push | CI | Open alerts | Missing files | Bot PRs |

Then three short lists. Give each entry the repo name and the exact next command.

- Critical: CI failing on the default branch, an open alert of high or critical severity, a public repo without a license
- Warnings: no README or .gitignore, alerts switched off, a bot pull request open for more than 30 days
- Candidates to archive: no push in 12 months and no open issue or pull request from another person. Leave a repo out when one of these two was not readable

End with the counts: repos checked of repos found, and the checks that were not readable.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/git/repo-health-audit.md
