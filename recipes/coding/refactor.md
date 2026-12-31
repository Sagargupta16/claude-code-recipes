# Refactor

> Restructure a file, function or module in small steps, with a plan you approve first and passing tests after every step.

## When to Use

- When a file or function has grown until every change to it is risky
- When the same logic lives in several places and has to change in one
- Before you add a feature to code that is hard to follow
- When you want to see the plan before anything is moved

## The Prompt

```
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
```

## Example

### Input

"Refactor `src/orders/process.ts`. It is one 280-line function and nobody dares to touch it."

### Output

```
Baseline: 31 tests cover this file, all passing. Not covered: what happens
when the payment succeeds and the stock update fails.

Used by: routes/orders.ts, jobs/retry-orders.ts, scripts/import.ts

Plan
1. Add 2 tests for the uncovered path. They pin down today's behavior: the
   order stays "paid" and an error is logged.
2. Extract validateOrder() (lines 14-71). It is pure, so it can be tested alone.
3. Extract priceOrder() (lines 72-140). scripts/import.ts has a copy of this
   logic and will use the function instead.
4. Delete the branch for `legacyCoupon` (lines 141-163). Nothing sets that
   field since the 2025-03 migration.
5. Rename `data2` to `reservedItems`.

Left alone: the order of payment and stock update. It looks wrong to me, but
changing it changes behavior.

Shall I go ahead?

[after "yes"]

Done in 5 steps. Tests: 31 passing before, 33 after. +164 -241 lines.
Public names changed: none.

Bug found, not fixed: process.ts:58 charges the customer before it checks the
stock. If the stock update fails, the order is paid and never shipped.
```

## Customization Tips

- **To skip the question**, add: "Do not wait for my answer after the plan. Go ahead if every step keeps the tests green."
- **For code without tests**, add: "Write the tests that pin down current behavior first and show them to me before you change the code."
- **For a large module**, add: "Do at most three steps in this run, so the diff stays reviewable."
- **To commit as you go**, add: "Commit after every step with a `refactor:` message."
- **To find out what to refactor**, run [Architecture Review](../code-review/architecture-review.md) first.

## Tags

`refactoring` `code-quality` `maintenance` `testing`
