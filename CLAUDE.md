# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

HireLens is a Frappe v16 application ("Hiring Smarter"). It has two layers:

- **Backend** (`hirelens/`): Python/Frappe module. DocTypes live under `hirelens/hirelens/` (the module named "HireLens"). App wiring is in `hirelens/hooks.py`.
- **Frontend** (`frontend/`): Vue 3 SPA built with Vite, styled with Tailwind CSS, using `frappe-ui` components. Served at `/frontend/<path>` via the route rule in `hooks.py`. Pages go in `frontend/src/pages/`.

The bench root is three levels up: `/Users/rafi/frappe/frappev16/hirelens/`. The default site is `site1.localhost` (webserver on port 8001, Vite dev server on port 8080).

## Development Commands

All `bench` commands must run from the bench root (`/Users/rafi/frappe/frappev16/hirelens/`).

```bash
# Start all services (backend + workers)
bench start

# Frontend dev server (proxies API calls to bench on port 8001)
cd apps/hirelens/frontend && yarn dev

# Build frontend assets into hirelens/public/frontend/
cd apps/hirelens/frontend && yarn build

# Apply schema changes after modifying a DocType
bench --site site1.localhost migrate

# Run all app tests
bench --site site1.localhost run-tests --app hirelens

# Run a single test module
bench --site site1.localhost run-tests --app hirelens --module hirelens.hirelens.<module>.<file>
```

## Linting & Formatting

Pre-commit runs automatically on `git commit`. To run manually:

```bash
# From apps/hirelens/
pre-commit run --all-files

# Python only (ruff)
ruff check hirelens/
ruff format hirelens/

# JS/Vue only (prettier + eslint)
cd frontend && npx prettier --write src/
```

Python style: **tabs** for indentation, double quotes, 110-char line length (enforced by ruff).

## Key Conventions

- **New DocTypes**: create via Frappe Desk, then export with `bench export-fixtures` or edit JSON in `hirelens/hirelens/<module>/<doctype>/`. After schema changes always run `bench migrate`.
- **Whitelisted Python APIs**: decorate with `@frappe.whitelist()` and call from the frontend via `frappe.call()` or `frappe-ui`'s `frappeRequest`.
- **Frontend data fetching**: use `frappe-ui`'s `createResource` / `createListResource` (already wired in `main.js` via `resourcesPlugin`).
- **Adding a new frontend page**: create `frontend/src/pages/MyPage.vue` and add a route in `frontend/src/router.js` (base path is `/frontend`).
- **hooks.py** is the central registry for doc events, scheduled tasks, permission hooks, and JS/CSS includes — uncomment and fill the relevant section rather than creating new files.

## For Testing

The site is at site1.localhost, credentials: Administrator/123 (use agent browser)

## Important

After completing a feature or phase, update the @specs/progress.md file
Use conventional commits for commit messages (feat, fix, etc.)
DO NOT force push to any remove github branch without approval