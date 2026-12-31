# UI Component Generator

> Build a React, Vue or Svelte component in the project's own style, with every state, keyboard support and tests.

## When to Use

- When a design needs a component the project does not have yet
- When a component has to work with a keyboard and a screen reader from the start
- When new components should match the existing ones in structure, styling and tests

## The Prompt

```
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
```

## Example

### Input

"A tag input for the article editor. Type a tag, press Enter, it becomes a chip. Backspace removes the last one. At most five." A React and TypeScript project with Tailwind and Vitest.

### Output

```
Nothing in src/components does this. The closest is ComboBox.tsx, and I follow
its structure.

| Prop     | Type                     | Default     | Required |
|----------|--------------------------|-------------|----------|
| value    | string[]                 | -           | yes      |
| onChange | (tags: string[]) => void | -           | yes      |
| max      | number                   | 5           | no       |
| label    | string                   | -           | yes      |
| error    | string                   | -           | no       |

States: default, focus, full (5 of 5), error, disabled by the fieldset around it

Created
- src/components/TagInput.tsx
- src/components/TagInput.test.tsx (11 tests)

Tests: 11 new, 248 in total, all passing. Type check and lint are clean.
Looked at: 320 px and 1280 px, light and dark, with a tag of 60 characters
(it is cut off and shows the full text in its label).

With a keyboard: type, Enter adds the tag, and a screen reader says "react
added, 3 of 5". Backspace in the empty field removes the last tag. Tab reaches
the remove button of each chip.

Not covered: pasting a list with commas adds one tag. Say so if you want it
split.
```

## Customization Tips

- **For an exact design**, attach the image and add: "Match this picture. Where it differs from the design tokens, use the tokens and tell me."
- **For a component library**, add: "Pass a ref through, accept a className, and support controlled and uncontrolled use."
- **For server components**, add: "Keep it a server component unless it needs state, and split off the part that does."
- **For translated apps**, add: "Take no text from the code. Every string comes in as a prop or from the translation file."
- **To test it in a whole flow**, continue with [E2E Test Writer](../testing/e2e-test-writer.md).

## Tags

`frontend` `react` `vue` `accessibility` `code-generation` `testing`
