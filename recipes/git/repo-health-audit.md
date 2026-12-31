# Repo Health Audit

> Check every GitHub repo you own for failing CI, open security alerts, missing files and staleness, and rank what needs work first.

## When to Use

- When you own more repos than you can open one by one
- Before you archive old projects or hand them over
- As a monthly check on alerts, licenses and dead pipelines
- Prerequisites: the [GitHub CLI](https://cli.github.com/), signed in with `gh auth login`

## The Prompt

```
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
```

## Example

### Input

"Audit my repos, public ones only." An account with 14 public repositories.

### Output

```
Checking 14 public repos (3 private ones left out).

| Repo           | Last push  | CI            | Open alerts      | Missing files | Bot PRs |
|----------------|------------|---------------|------------------|---------------|---------|
| acme/api       | 2026-11-02 | failing: test | 1 critical       | -             | 4       |
| acme/old-site  | 2024-08-19 | none          | alerts off       | LICENSE       | 0       |
| acme/cli       | 2026-11-20 | passing       | 0                | -             | 1       |
| ... 11 more, all passing with no alerts                                                 |

Critical
- acme/api: the workflow "test" has failed on main since 2026-10-28.
  gh run view 7719203 --repo acme/api --log-failed
- acme/api: 1 critical alert.
  gh api "repos/acme/api/dependabot/alerts?state=open&severity=critical"
- acme/old-site: public without a license, so nobody may reuse the code.

Warnings
- acme/old-site: Dependabot alerts are switched off. That is not "0 alerts".

Candidates to archive
- acme/old-site: no push for 27 months, no open issue or pull request.
  gh repo archive acme/old-site

Checked 14 of 14 repos. Not readable: 0.
```

## Customization Tips

- **For an organization**, change the first command to `gh repo list <org> ...` and add: "Report who pushed last to each repo."
- **To include private repos**, add: "Include my private repos and mark them in the table."
- **For repos without GitHub Actions**, add: "Read the CI state from `gh api repos/{owner}/{repo}/commits/{default_branch}/status` instead."
- **To act on the result**, add: "After the report, wait. I will name the repos you may fix, one pull request per repo."
- **To keep the result in a file**, use [Status Dashboard](status-dashboard.md), which updates the same numbers in place.

## Tags

`github` `git` `automation` `security` `maintenance` `monitoring`
