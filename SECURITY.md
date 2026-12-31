# Security Policy

## Reporting a vulnerability

Please do not open a public issue or pull request for a security problem.

Report it privately instead, in either of these ways:

- On GitHub: open the **Security** tab of this repository and choose **Report a vulnerability**.
- By email: write to **sg85207@gmail.com** with the subject `[agent-recipes security]`.

Include the file, the agent you ran it with, how to reproduce it, and the impact you expect. You
should get a first response within 7 days, and we will agree on a fix and a disclosure timeline
together.

## Supported versions

Security fixes go to the latest version on the default branch. Older versions are not
patched.

## What counts

The recipes run on your machine, with your agent and your credentials. So a problem can sit in a
script, and also in the text of a prompt:

- A way to run code, leak data or bypass a protection through this repository's code or
  configuration, for example a command that gets past `block-dangerous-commands.sh`.
- A prompt that tells an agent to read, print or send secrets, `.env` files or source code.
- A prompt that leads an agent to push, merge, deploy or delete without the user asking for it, or
  that contains a destructive command or pipes remote content into a shell.
- A malicious or misleading link in a recipe.
- Secrets committed to the repository (API keys, tokens, private keys). Report these privately
  so they can be rotated before anything is made public.

Not a security problem: a recipe with poor or wrong output (open a normal issue), or a flaw in an
agent or CLI that a recipe mentions (report it to its maintainers).
