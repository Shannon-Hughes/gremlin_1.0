# Gremlin 1.0

A modular, command-line personal productivity application written in Python with SQLite. Gremlin combines practical task management with a playful personality and local storage for personal context.

## Features

- Create tasks, track their status, assign tasks, and view completion history.
- Generate daily or weekly recurring tasks when the application starts.
- Recommend open tasks using rule-based scoring that considers mood, effort, pressure, status, and assignment.
- Manage dated alerts and view current and past alerts.
- Store meals and their ingredients.
- Maintain a user profile and category-tagged memory notes.
- Create conversation threads, manually store messages, and tag or retrieve threads.
- Assemble a printable context packet from a companion profile, tasks, alerts, and stored context.
- Provide randomized greetings, titles, fortunes, and mood-based responses.

## Technologies

Python · SQLite · Command-line interface · Relational database design · Rule-based recommendation logic

All runtime imports are either from the Python standard library or local project modules. No third-party packages, API keys, or external services are required.

## Getting started

1. Install Python 3 if necessary (the original project was developed with Python 3.14; the portfolio copy was smoke-tested with Python 3.13).
2. Download or clone this repository and open a terminal in the project folder.
3. Run:

```sh
python gremlin.py
```

On Windows, `py gremlin.py` is an alternative if the Python launcher is installed. On macOS or Linux, use `python3 gremlin.py` if needed.

Gremlin creates its own empty `gremlin.db` on first launch. Select a numbered menu option to explore the application. To try task recommendations, add an open task with an effort and pressure level, then choose the recommendation option in the Task Menu.

## Project organization

| File / directory | Purpose |
| --- | --- |
| `gremlin.py` | Main CLI, menus, and user interaction |
| `db.py` | SQLite schema initialization and database operations |
| `tasks.py`, `alerts.py`, `meals.py` | Application logic for tasks, alerts, and meal records |
| `cli_helpers.py` | Reusable input and menu validation |
| `memory/` | User profile and stored context logic |
| `personality/` | Mood, tone preferences, and response selection |
| `conversations.py` | Conversation threads, messages, and tags |
| `state_summary.py`, `context_builder.py` | State summaries and printable companion context |
| `companion_profiles.py`, `companion_profiles/` | Profile loading and a generic example profile |
| `fortune_cookie.py`, `fortunes.txt`, `title_assign.py` | Personality and randomized responses |
| `tools/peek_db.py` | Optional development utility for inspecting or deleting task records |

## Scope and limitations

This is an early personal software project, not a production service. Alerts are displayed in the application; there is no background notification service. The context builder is an exploratory foundation for a possible future language-model integration; this version does not call a language model or generate AI conversation responses. Task recommendations are rule-based, not machine learning. The database is local and is not encrypted by the application.

For future development, potential directions include a graphical interface, improved scheduling, automated tests, and a more robust persistence layer.

## Privacy and portfolio packaging

The original personal database, private development notes, companion prompt documents, local Git history, and generated files are not included in this public-facing copy. A generic companion profile preserves the context-preview feature. The original application logic is retained. Runtime data is ignored by Git. Review any data or custom profile text before committing it publicly.

The optional database utility is destructive when deleting a task; run it only from the repository root after backing up your local database:

```sh
python tools/peek_db.py
```
