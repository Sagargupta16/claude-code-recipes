---
name: root-cause-debug
description: >-
  Find the cause of a bug from evidence, fix it with the smallest change, and prove it with a test that failed before. Use it when a bug has been "fixed" before and came back; when the error message points at a place that looks correct; when a bug happens only sometimes, or only in one environment; when you want a regression test together with the fix.
---

<!-- Generated from recipes/coding/root-cause-debug.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Root Cause Debug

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

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/coding/root-cause-debug.md
