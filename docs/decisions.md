# Decisions

A short record of each tool or design choice and the reason(s) why I made those decisions

## 1. Web framework: FastAPI

- **Date:** 2026-12-15
- **Alternatives:** Flask, Django
- **Why:** The application is designed to be deliberately small since infrastructure was the main point of this project. I wanted something light that did not need much setup. FastAPI gave me request validation and an API docs page for free, which meant less code to maintain and an easy way to test.
- **Trade-off:** FastAPI has a smaller ecosystem compared to Flask. If a slow call that isn't async is made inside an async def endpoint, every other request is blocked until it finishes. FastAPI is also built on Starlette and Pydantic: a breaking change in either library can break this app

