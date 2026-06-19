# To-Do API

A REST API for managing tasks, built with FastAPI and backed by a SQLite
database. Full CRUD over HTTP, with data that persists between restarts.

## Endpoints

| Method | Path        | Description      |
| ------ | ----------- | ---------------- |
| GET    | /tasks      | List all tasks   |
| POST   | /tasks      | Create a task    |
| PUT    | /tasks/{id} | Mark a task done |
| DELETE | /tasks/{id} | Delete a task    |

## What I practiced

REST principles, HTTP verbs mapped to CRUD, building a FastAPI backend,
request validation with Pydantic, path/body parameters, SQL (INSERT/SELECT/
UPDATE/DELETE), parameterized queries, database connections, and the
stateless request model.
