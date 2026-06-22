# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Activate virtual environment (Windows)
.venv\Scripts\activate

# Run the development server (port 5001)
python app.py

# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run a single test file
pytest tests/test_auth.py

# Run a single test by name
pytest -k "test_login"
```

## Architecture

This is **Spendly**, a Flask expense tracker web app with SQLite. It is a step-by-step tutorial project — many features are scaffolded as stubs for students to implement.

**Entry point:** `app.py` — single file containing the Flask app and all route definitions. Routes that aren't implemented yet return plain strings like `"coming in Step N"`.

**Database layer:** `database/db.py` — to be implemented with three functions:
- `get_db()` — returns a SQLite connection with `row_factory` set and foreign keys enabled
- `init_db()` — creates tables using `CREATE TABLE IF NOT EXISTS`
- `seed_db()` — inserts sample data

The SQLite file (`expense_tracker.db`) is gitignored and generated at runtime.

**Templates:** Jinja2 templates in `templates/`. All pages extend `base.html`, which provides the navbar, footer, and shared `<head>` (Google Fonts: DM Serif Display + DM Sans). The `{% block content %}` and `{% block scripts %}` are the primary extension points.

**Static assets:** `static/css/style.css` (all styles) and `static/js/main.js` (shared JS stub — page-specific scripts go in `{% block scripts %}` in their template).

## Implementation roadmap

The placeholder routes in `app.py` follow a numbered step sequence:
1. Database setup (`database/db.py`)
3. Logout (`/logout`)
4. Profile page (`/profile`)
7. Add expense (`/expenses/add`)
8. Edit expense (`/expenses/<id>/edit`)
9. Delete expense (`/expenses/<id>/delete`)

Auth routes (`/login`, `/register`) render templates but don't yet POST-handle form data — those handlers need `methods=["GET", "POST"]` added and session logic wired in.

## Key details

- Currency is Indian Rupees (₹); the app targets an Indian audience
- `SECRET_KEY` must be set on `app` before sessions work — use `.env` (gitignored)
- `pytest-flask` is available; use the `app` fixture pattern from `pytest-flask` for route tests
