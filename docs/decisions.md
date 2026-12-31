# Decisions

A short record of each tool or design choice and the reason(s) why I made those decisions

## 1. Web framework: FastAPI

- **Date:** 2026-12-15
- **Alternatives:** Flask, Django
- **Why:** The application is designed to be deliberately small since infrastructure was the main point of this project. I wanted something light that did not need much setup. FastAPI gave me request validation and an API docs page for free, which meant less code to maintain and an easy way to test.
- **Trade-off:** FastAPI has a smaller ecosystem compared to Flask. If a slow call that isn't async is made inside an async def endpoint, every other request is blocked until it finishes. FastAPI is also built on Starlette and Pydantic: a breaking change in either library can break this app

## 2. Local database: SQLite

- **Date:** 2026-12-30
- **Alternatives:** Postgres
- **Why:** SQLite is quick to set up for testing and learning purposes. There's no database server to install or run since the database itself is a single file.
- **Trade-off:** Once I'm using Kubernetes, I would switch over to Postgres so the pods would share the same database. If I were to continue to use SQLite, each pod would have their own local database. If a pod were to restart, the data would be lost.

## 3. Creating tables: create_all, for now

- **Date:** 2026-12-30
- **Alternatives:** Alembic migrations
- **Why:** create_all is enough for now. I am able to delete the database and create a new one. Once the project becomes large enough where the data it holds actually matters, I'll switch over to Alembic migrations in order to preserve the data while changing the tables.
- **Trade-off:** create_all won't be able to change a table that already exists. If I were to change a model after the table is created, the code and the database would disagree (schema drift). The only fix would be to delete the database and lose the data.