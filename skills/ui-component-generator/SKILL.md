---
name: ui-component-generator
description: >-
  Build a React, Vue or Svelte component in the project's own style, with every state, keyboard support and tests. Use it when a design needs a component the project does not have yet; when a component has to work with a keyboard and a screen reader from the start; when new components should match the existing ones in structure, styling and tests.
---

<!-- Generated from recipes/coding/ui-component-generator.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# UI Component Generator

Build the UI component I describe. It has to fit into this project as if it had always been there.

## 1. LEARN THE PROJECT

- Framework, language and styling (Tailwind, CSS Modules, styled-components, a component library), from the package file and the existing components.
- Read two components that are close to this one. Note the file names, folders, exports, how props are declared, how variants are written, and where tests and stories live.
- Look for something that already does the job: a component in this repo, or one in the UI library it uses. If there is one, tell me before you build a second.
- Find the design tokens (colors, spacing, radius, type) and use them. Add no new color or size while a token fits.

## 2. SHOW ME THE INTERFACE

Before the code:

- props: name, type, default, required, and one line on each
- events or callbacks, and slots or children
- the states it can be in: default, hover, focus, disabled, loading, empty, error. Leave out the ones that cannot happen.
- how it is used: one short example

Keep the props few. If two booleans exclude each other, make them one prop with named values.

If my description leaves open something that changes this interface, ask. Otherwise go on.

## 3. BUILD IT

- The right HTML element first: a button is a `<button>`, a dialog is a `<dialog>`. Use an ARIA attribute only for what HTML cannot say.
- Keyboard: everything a mouse can do, in a sensible Tab order, with a visible focus. Escape closes what opened. Focus goes into a dialog and comes back to where it was.
- Text contrast of at least 4.5 to 1, and never color alone to carry a meaning. Respect `prefers-reduced-motion`.
- It works at 320 px width, with very long text, with no data and with a lot of data.
- Support light and dark if the project does.
- No memoization by habit. Add it only where a re-render is measurably slow.

## 4. TEST IT

Tests with the project's own setup, written from the user's side: find elements by role and name, click, type, and check what the user sees. Cover each state from step 2, the keyboard, and the callbacks with their arguments. Run an automated accessibility check if the project has one.

If the project uses Storybook, add one story per state.

Then run the type checker, the linter and the tests, and look at the component in a browser at 320 px and at desktop width. If you cannot open a browser, say so instead of claiming that it looks right.

## 5. REPORT

- files created and changed
- the final props
- test results, and which widths and states you looked at
- what a keyboard user does, step by step
- what is not covered

Do not commit unless I ask for it.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/coding/ui-component-generator.md
