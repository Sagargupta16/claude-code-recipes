# Docstring Writer

> Add JSDoc, docstrings or doc comments to the public functions and types of a file, only where they tell the reader something the code does not.

## When to Use

- When a library or shared module has public functions without documentation
- When editor hints and generated API docs are empty or out of date
- When a function has a rule, a unit or an error that its signature does not show

## The Prompt

```
Document the code I name (a file, a folder or a single function) with the comment format of its language: JSDoc or TSDoc, Python docstrings, Go doc comments, Rust `///`, Javadoc.

## 1. LOOK FIRST

- Read the files and, for each public function, class and type, at least one place that calls it. The call often shows what the signature hides.
- Find the style in use: which docstring format (Google, NumPy, reST), whether examples are written, how long comments are. Follow it. If the project has none, use the usual one of the language, and for Python the Google style.
- Private helpers and one-line functions with a clear name need no comment. Skip them.

## 2. WRITE

For each public item:

- One sentence that says what it does for the caller, not how it works inside.
- What the signature cannot say: units, ranges, formats, defaults, what null or an empty list means, whether the input is changed, order, side effects, cost.
- Every error that a correct call can meet, and when. Read the code for this, including the functions it calls. Leave out errors that only a wrong type can cause.
- One short example for the functions a newcomer starts with. It has to run.

Do not restate the name: "id: the id" is noise. Write "id: the public id from the URL, not the database key", or leave it out. Do not repeat types that the language already declares.

Existing comments: keep what is true, correct what is wrong, and tell me about each correction. When code and comment disagree and you cannot tell which one is right, ask me. Do not document a bug as if it were a feature: leave it out of the comment and put it in the report.

## 3. CHECK

Change nothing but comments and docstrings. Prove it: compare the files with how they were before you started, not with the last commit, and look at every changed line. A formatter that runs after an edit can change code lines too; take those changes back. Run the doc linter or doc tests if the project has them, and run every example you wrote.

## 4. REPORT

- files changed and items documented
- comments you corrected: what they said and what the code does
- items you skipped and why
- anything that looked like a bug while you read, with file and line
```

## Example

### Input

"Document `src/cache.py`." Five functions, one with an outdated docstring, Google style in the rest of the project.

### Output

```
Documented 3 of 5 functions in src/cache.py. The diff has docstrings only.

def get(key: str, max_age: float | None = None) -> bytes | None:
    """Return the cached value, or None when it is missing or too old.

    Args:
        key: Any string. Keys longer than 250 bytes are hashed first.
        max_age: Oldest accepted age in seconds. None accepts any age.

    Raises:
        CacheUnavailable: When Redis does not answer within 200 ms. A caller
            that can work without the cache should catch it.

    Example:
        >>> put("greeting", b"hello")
        >>> get("greeting")
        b'hello'
    """

Corrected: put() said that values expire after one hour. The code has used
24 hours since DEFAULT_TTL changed.

Skipped: _hash() and _connect(), private and clear from their names.

Looks like a bug: src/cache.py:61, delete() returns True also when the key did
not exist. Its caller in sessions.py treats that as "logged out".

Doc tests: 2 examples run, 2 passed.
```

## Customization Tips

- **For a whole package**, add: "Start with the names that the package exports at its top level, and stop after 20 so that I can review."
- **For generated API docs**, add: "Build the docs afterwards and list every warning."
- **To find gaps only**, add: "Do not edit. List the public items without documentation, the most used ones first."
- **For HTTP endpoints**, use [API Docs Generator](api-docs-generator.md), which documents requests and responses.

## Tags

`documentation` `docstrings` `jsdoc` `code-quality`
