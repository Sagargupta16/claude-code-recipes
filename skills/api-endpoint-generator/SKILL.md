---
name: api-endpoint-generator
description: >-
  Add REST endpoints to an existing backend in the style the project already uses, with validation, error handling and tests. Use it when a new resource needs create, read, update and delete endpoints; when you want to agree on the paths and status codes before any code is written; when new endpoints should look like the ones the project already has.
---

<!-- Generated from recipes/coding/api-endpoint-generator.md by scripts/build-skills.sh. Edit the recipe, then rerun the script. -->

# API Endpoint Generator

Add REST API endpoints for the resource I describe. They have to look as if the people who wrote the rest of this backend had written them.

## 1. LEARN THE PROJECT

Find the framework, the database layer, the validation library, the test setup and the place where routes, handlers, models and tests live. Then read two existing endpoints from start to end, with their tests when they have any, and note how they handle:

- names, folders and registration of a route
- validation and the shape of an error response
- authentication, and the check that a caller may touch this record
- pagination, filters and sorting
- database access, transactions and migrations

If there is no backend here yet, ask me which stack to use. Do not pick one.

If the project has no authentication, no database or no tests, say so in the design and skip the lines below that need them. Do not invent a sign-in system. Without one, say plainly that anyone who can reach the server can call these endpoints.

## 2. AGREE ON THE DESIGN

Show me this before you write code:

- the fields with their types, which are required, which are unique, and the limits you assume (for a resource that exists, only what changes)
- one row per endpoint: method, path, what it does, who may call it, status codes
- one request body and one response body as an example
- what you assumed, because I did not say it

Follow the project where it already has a convention, also where you would have chosen differently. Then wait for my answer.

## 3. BUILD IT

- The model or table with its constraints, an index for every column that a list filters or sorts by, and a migration when the project uses them. Do not run a migration against a shared database.
- Validation of the body, the path and the query, before anything is stored or changed. Fields of an update are optional.
- Handlers with the project's status codes. A new list is always paginated and has a maximum page size.
- Authorization on every endpoint: signed in is not enough, the caller has to be allowed to see or change this record.
- Errors in the project's format. A unique constraint that is hit gives a clear message and not a 500. No stack trace or SQL ever reaches the caller.

Add no dependency the project does not have, unless you ask first. When you find a bug in an endpoint that was already there, report it and leave it as it is.

## 4. TEST IT

Write tests with the project's own setup. For each endpoint, whatever applies to it: the normal case, invalid input, a missing record, no sign-in, and a signed-in user who may not touch the record. Add a duplicate for unique fields and the page limits for lists.

Run the whole test suite, and the linter and the type checker if the project has them. Then start the server with a local or throwaway database and call every new endpoint twice, once with a good request and once with a bad one. Show each request, its status and its body, and stop the server. If the project is only set up for a shared database, do not make these calls and say so in the report.

## 5. REPORT

- the files you created and changed
- the endpoints, one row each
- test results, and the real calls from step 4
- what is left for me: running the migration, a rate limit, docs, bugs you found and left, anything you assumed

Do not commit unless I ask for it.

---

The source recipe, with a worked example and customization tips, is https://github.com/Sagargupta16/agent-recipes/blob/main/recipes/coding/api-endpoint-generator.md
