# API Endpoint Generator

> Add REST endpoints to an existing backend in the style the project already uses, with validation, error handling and tests.

## When to Use

- When a new resource needs create, read, update and delete endpoints
- When you want to agree on the paths and status codes before any code is written
- When new endpoints should look like the ones the project already has

## The Prompt

```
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
```

## Example

### Input

"Add endpoints for `projects`. A project has a name, an optional description and an owner. Only the owner may change it." A FastAPI service with SQLAlchemy, Alembic and pytest.

### Output

```
I read routers/teams.py and routers/invites.py and follow them.

Fields: id (uuid), name (1 to 120 characters, unique per owner), description
(up to 2,000 characters, optional), owner_id, created_at, updated_at

| Method | Path               | What it does      | Who       | Status codes       |
|--------|--------------------|-------------------|-----------|--------------------|
| GET    | /api/projects      | list my projects  | signed in | 200, 401           |
| POST   | /api/projects      | create            | signed in | 201, 401, 409, 422 |
| GET    | /api/projects/{id} | read one          | owner     | 200, 401, 404      |
| PATCH  | /api/projects/{id} | change            | owner     | 200, 401, 404, 409, 422 |
| DELETE | /api/projects/{id} | delete            | owner     | 204, 401, 404      |

I assumed:
- Someone else's project answers 404 and not 403, because routers/teams.py
  does it that way.
- PATCH and not PUT, for the same reason.
- 20 projects per page, at most 100.

Shall I build this?
```

## Customization Tips

- **To skip the question**, add: "Do not wait for my answer after the design. List your assumptions in the report instead."
- **For a public API**, add: "Add rate limits, an idempotency key on POST, and the OpenAPI entries."
- **For GraphQL or gRPC**, replace the table in step 2 with: "one line per query and mutation" or "the .proto messages and services".
- **For soft deletes**, add: "DELETE sets deleted_at, and every read leaves out deleted rows."
- **To check the result**, run [Input Validation](../security/input-validation.md) on the new files, and [API Docs Generator](../documentation/api-docs-generator.md) for the reference.

## Tags

`api` `backend` `rest` `code-generation` `testing`
