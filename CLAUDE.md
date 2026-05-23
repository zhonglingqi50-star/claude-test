# CLAUDE.md

This file provides guidance to AI assistants (Claude Code and similar tools) working in this repository.

## Repository Overview

**Name:** claude-test
**Owner:** zhonglingqi50-star
**Purpose:** A sandbox for experimenting with Claude Code workflows. Contains a small Python CLI task manager as a realistic practice project.

## Project Structure

```
claude-test/
├── CLAUDE.md               # This file — AI assistant guidance
├── pyproject.toml          # Project metadata, ruff & pytest config
├── .gitignore
├── src/
│   └── tasks/
│       ├── __init__.py
│       ├── core.py         # Pure business logic (add/list/complete/delete tasks)
│       └── cli.py          # argparse CLI entry point
└── tests/
    └── test_core.py        # pytest unit tests for core logic
```

## Tech Stack

- **Language:** Python 3.11+
- **CLI framework:** `argparse` (stdlib)
- **Storage:** JSON file at `~/.tasks.json`
- **Linter:** `ruff`
- **Tests:** `pytest`
- **Build:** `setuptools` / `pyproject.toml`

## Setup

```bash
pip install -e .
pip install pytest ruff
```

## Common Commands

```bash
# Run tests
python -m pytest

# Lint
python -m ruff check src/ tests/

# Auto-fix lint issues
python -m ruff check --fix src/ tests/

# Use the CLI
tasks add "Buy milk"
tasks list
tasks done 1
tasks delete 1
```

## Architecture

The codebase is split into two layers:

- **`core.py`** — pure functions that take an explicit `path` argument. No global state, easy to test.
- **`cli.py`** — thin argparse wrapper around `core.py`. The `main()` function accepts an optional `argv` list for testability.

## Development Workflow

### Branch Strategy

- **Default branch:** `main`
- **Feature branches:** `claude/<description>-<id>` for AI-driven changes; `feat/<description>` for manual work
- Never push directly to `main` — always open a pull request

### Before Every Commit

```bash
python -m ruff check --fix src/ tests/
python -m pytest
```

Both must pass cleanly.

### Commit Conventions

Use imperative, lowercase commit messages:

```
add due-date field to tasks
fix complete_task not persisting changes
refactor: extract _load/_save helpers
```

### Pull Requests

- Open as **draft** until ready for review
- Title: under 70 characters
- Body: brief bullet summary + test plan checklist

## AI Assistant Guidelines

### What to do

- Run `pytest` and `ruff check` before reporting a task as done
- Keep `core.py` and `cli.py` separate — business logic stays in `core.py`
- Pass `path` explicitly in tests; never rely on `DEFAULT_PATH` in test code
- Update this file when the structure or conventions change

### What to avoid

- Do not add dependencies without a clear reason (stdlib-first)
- Do not add comments that restate what the code already says
- Do not push to `main` directly
- Do not commit `~/.tasks.json` or any other data files (covered by `.gitignore`)

### Security

- The CLI only reads/writes a local JSON file — no network, no user-supplied shell commands
- Validate external inputs at system boundaries if the project ever gains network access
