# Spec: Registration

## Overview

Upgrade the existing `GET /register` stub into a fully working registration flow. Visitors fill in their name, email, and password; the server validates the input, hashes the password, writes a new row to the `users` table, and redirects to the login page. This is the first step that writes user-supplied data to the database.

## Depends on

- Step 1 — Database setup (`users` table, `get_db()`, and `init_db()` must be implemented and working)

## Routes

- `POST /register` — process the registration form — public

The existing `GET /register` route stays as-is; the same function gains a POST branch.

## Database changes

No new tables or columns. Add two helper functions to `database/db.py`:

- `get_user_by_email(email)` — returns a `sqlite3.Row` for the matching user, or `None` if not found
- `create_user(name, email, password_hash)` — inserts a new user row and returns the new `id`

## Templates

- **Modify:** `templates/register.html`
  - Add `method="POST"` and `action="{{ url_for('register') }}"` to the `<form>` element
  - Render an inline error message above the submit button when the route passes an `error` variable
  - Re-populate `name` and `email` fields from request data after a validation failure so the user does not retype them

## Files to change

- `app.py` — update `register()` to accept GET and POST; add form validation and user creation logic calling db helpers
- `database/db.py` — add `get_user_by_email()` and `create_user()`
- `templates/register.html` — wire form action/method; display error; pre-fill fields on error

## Files to create

None.

## New dependencies

No new pip packages. Use:
- `werkzeug.security.generate_password_hash` — already installed
- `flask.request`, `flask.redirect`, `flask.url_for` — already in Flask

## Rules for implementation

- No SQLAlchemy or ORMs
- Parameterised queries only — never f-strings in SQL
- Passwords hashed with `werkzeug.security.generate_password_hash` before any DB write
- Use CSS variables — never hardcode hex values in templates or styles
- All templates extend `base.html`
- DB logic lives in `database/db.py` only — the route function calls helpers, never runs queries directly
- Validate server-side: all three fields required, passwords must match, email must not already exist
- On any validation error: re-render the form (do not redirect) and pass an `error` string and the submitted `name`/`email` back to the template
- On success: redirect to `url_for('login')` — do not create a session (that is Step 3)
- Use `abort(500)` for unexpected DB errors

## Definition of done

- [ ] Submitting valid name, email, and matching passwords creates a new row in `users`
- [ ] The stored `password_hash` is never the plain-text password (confirm with a DB query)
- [ ] Submitting a duplicate email shows an error on the form; no new row is inserted
- [ ] Submitting mismatched passwords shows an error; no DB write is attempted
- [ ] Submitting with any blank field shows an error; no DB write is attempted
- [ ] After a validation error the `name` and `email` fields are pre-filled with what the user typed
- [ ] Successful registration redirects to `/login`
- [ ] The app starts and the route responds without errors
