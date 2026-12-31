# Root Cause Debug

> Find the cause of a bug from evidence, fix it with the smallest change, and prove it with a test that failed before.

## When to Use

- When a bug has been "fixed" before and came back
- When the error message points at a place that looks correct
- When a bug happens only sometimes, or only in one environment
- When you want a regression test together with the fix

## The Prompt

```
Find the root cause of the bug I describe and fix it. Work from evidence: every step below ends in something you ran or read, never in a guess.

## 1. UNDERSTAND THE REPORT

Write down in one line each: what happens, what should happen, how to trigger it, where it happens (version, environment, data), and how often. If a missing fact would change what you do next, ask me for it. Otherwise state your assumption and go on.

## 2. REPRODUCE IT

Search the code for the error text, the function or the UI text from the report, and read the path from the entry point to the failure. Then make the bug happen with one command. The best form is a small failing test; a script or a request is fine.

Show the command and the line of output that proves the failure. If you cannot reproduce it after three different attempts, stop, list what you tried and what you ruled out, and tell me what you need.

## 3. FIND THE CAUSE

- Follow the data from the entry point and find the first place where a value is wrong. The place that throws is often not that place.
- Check what changed: `git log --oneline -20 -- <file>` on the files involved. When an older version worked, use `git bisect`.
- Write down one hypothesis at a time, together with the observation that would prove it wrong. Then make that observation.
- A cause counts only when it explains every symptom in the report, including why it does not happen in the cases that work.

State the result before you edit anything: the file and line, what is wrong there, and how it leads to what I saw. Then go on, you do not have to wait for my answer.

## 4. FIX IT

- Change the cause and not the symptom. A null check at the crash site is a fix only when null is a valid value there.
- Make the smallest change that fixes it. No cleanup and no renames along the way.
- Search for the same mistake in other places. Fix the ones that have the same cause and list the ones you are not sure about.

## 5. PROVE IT

Run the reproduction from step 2 again without changing it. It has to pass now. Keep it as a regression test with a name that describes the bug; when it was a script or a request, write the same check as a test. Then run the full test suite.

If the reproduction still fails after two different fixes, your cause is wrong: go back to step 3 instead of adding a third fix.

## 6. REPORT

Leave out a line that has nothing to say.

- Bug: one sentence
- Cause: file and line, and the chain from there to the symptom
- Since: the commit that introduced it, or "unknown"
- Fix: what changed and why it is enough
- Proof: the command, its result before and its result after, and the result of the full suite
- Same mistake elsewhere: places fixed, places to check
- Risk: what this fix could change for other callers

Do not commit unless I ask for it.
```

## Example

### Input

"Invoice totals are sometimes one cent off. It is always the larger invoices. `POST /invoices` returns 1204.67 and our accounting tool says 1204.68."

### Output

```
Bug: invoice totals are one cent too low on some invoices with many lines.

Cause: src/billing/total.ts:22 rounds the tax of every line and then adds the
rounded values. The accounting tool adds first and rounds once. With 3 lines
the difference rarely reaches half a cent, with 40 lines it often does, which
is why only the larger invoices were wrong.

Since: 8f31c0a (2026-09-14), "show tax per line". Before it, tax was computed
on the sum.

Fix: total.ts:22 now adds the unrounded tax and rounds the sum. The value
shown per line is still rounded, but no longer used in the total.

Proof: npx vitest run src/billing/total.test.ts -t "40 lines"
  before: expected 1204.68, received 1204.67
  after:  1 passed
  full suite: 341 passed

Same mistake elsewhere: src/billing/credit-note.ts:31, fixed the same way.
To check: src/reports/monthly.ts:77 also rounds per row, but its spec asks for
that.

Risk: 212 stored invoices keep their old totals. This fix does not touch them.
```

## Customization Tips

- **For a diagnosis without a change**, add: "Stop after step 3. Do not edit any file."
- **For production incidents**, add: "Start from the logs between <time> and <time>. Do not run anything against production except read-only queries."
- **For bugs that happen only sometimes**, add: "Run the reproduction 50 times and report the failure rate before and after the fix."
- **For frontend bugs**, add: "Reproduce it in a real browser and include the first console error and the failing request."
- **To commit the fix**, continue with [Commit Message](../git/commit-message.md).

## Tags

`debugging` `testing` `bug-fix` `root-cause`
