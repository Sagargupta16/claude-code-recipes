---
name: refactor
description: >-
  Restructure a file, function or module in small steps, with a plan you approve first and passing tests after every step. Use it when a file or function has grown until every change to it is risky; when the same logic lives in several places and has to change in one; before you add a feature to code that is hard to follow; when you want to see the plan before anything is moved.
---

<!-- Generated from recipes/coding/refactor.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# Refactor

Refactor the code I name (a file, a function, a module or a pattern). The behavior must stay exactly the same: same outputs, same errors, same side effects, same public names unless I agree to change them.

## 1. UNDERSTAND IT

- Read the target and everything that calls, imports or extends it.
- Find the tests that cover it and run them, together with the linter and the type checker if the project has them. Write down the results as the baseline.
- If important behavior has no test, say which, and propose tests that pin down what the code does today, including behavior that looks wrong. Those come first in the plan.

Tell me in a few lines: what the target does, who depends on it, what the tests cover, and what makes it hard to change. If it is fine as it is, say that and stop.

## 2. PROPOSE A PLAN

A numbered list of small steps. For each one: what changes, which files, and what gets easier because of it. Order the steps so that the project builds and the tests pass after each one.

Prefer the plain moves: delete dead code, rename, extract a function, inline a pointless wrapper, move code to where it is used, split a file by responsibility. Add an interface, a class hierarchy or a pattern only when two real cases need it today, or when I named the second one.

Say what you leave alone and why. Then wait for my answer before you change anything.

## 3. DO IT

One step at a time. After each step run the tests that cover the target, and the build or type check if there is one.

- A test fails: undo or fix that step before the next one. Do not change a test to make it pass, unless it checked a private detail that moved, and then tell me.
- You find a bug: do not fix it here. Write it down for the report, because a refactoring that also changes behavior cannot be reviewed.
- Update imports, references, comments and docs that name what moved.

## 4. CHECK AND REPORT

Run the full test suite and everything else from the baseline, and compare. When the target only computes a result and touches no file, database or network, also run the old version and the new one on many generated inputs, bad ones included, and compare the results and the errors. Tests rarely cover rounding, order, or which error comes first. Then report:

- each step and the files it touched
- tests: before and after, and the comparison of old and new if you ran one
- lines added and removed, code and tests apart, new files included
- public names that changed, or "none"
- bugs found and left alone, with file and line
- what you would do next, if anything

Do not commit unless I ask for it.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/coding/refactor.md
