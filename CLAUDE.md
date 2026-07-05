# CLAUDE.md

This file provides guidance to AI assistants (Claude Code and similar tools) working in this repository.

## Repository Overview

**Name:** claude-test
**Owner:** zhonglingqi50-star
**Purpose:** A sandbox for experimenting with Claude Code workflows. Contains a small Python CLI task manager as a realistic practice project for developing and testing AI-driven development practices.

## Project Structure

```
claude-test/
├── CLAUDE.md               # This file — AI assistant guidance
├── pyproject.toml          # Project metadata, build config, ruff & pytest settings
├── .gitignore              # Excludes *.json, .venv, build artifacts, cache
├── src/
│   └── tasks/
│       ├── __init__.py     # Empty package marker
│       ├── core.py         # Pure business logic (add/list/complete/delete tasks)
│       └── cli.py          # argparse CLI entry point; thin wrapper around core
└── tests/
    ├── __init__.py         # Empty package marker
    └── test_core.py        # pytest unit tests for core logic
```

## Tech Stack

- **Language:** Python 3.11+ (features: type hints, `from __future__ import annotations`)
- **CLI framework:** `argparse` (stdlib, no external deps)
- **Storage:** JSON file at `~/.tasks.json` (single-file, human-readable)
- **Linter:** `ruff` with E/F/I/UP rules (errors, undefined names, imports, syntax upgrades)
- **Tests:** `pytest` with fixtures (`tmp_path` for isolation)
- **Build:** `setuptools` via `pyproject.toml`

## Setup

```bash
pip install -e .             # Editable install; creates 'tasks' CLI command
pip install pytest ruff      # Dev dependencies
```

## Common Commands

```bash
# Run tests with verbose output
python -m pytest -v

# Lint check (errors & fixes only)
python -m ruff check src/ tests/

# Auto-fix all linting issues
python -m ruff check --fix src/ tests/

# Use the CLI
tasks add "Buy milk"         # Adds new task, prints ID and title
tasks list                   # Shows all tasks with status ([x] = done, [ ] = open)
tasks done 1                 # Mark task 1 as complete
tasks delete 1               # Remove task from list
tasks --help                 # Show usage
```

## Architecture & Design Patterns

### Layering: Core vs. CLI

The codebase enforces strict separation:

- **`core.py`** — Pure functions with no side effects on globals. All functions accept an explicit `path` parameter (default: `~/.tasks.json`). Functions return data, not print. Stateless and fully testable.
- **`cli.py`** — Thin wrapper around core. Handles argument parsing, user I/O, and error display. The `main()` function accepts optional `argv` for testability (allows CLI testing without subprocess).

### Data Structure

Tasks are stored as a JSON array of objects:

```json
[
  {"id": 1, "title": "Buy milk", "done": false},
  {"id": 2, "title": "Read book", "done": true}
]
```

- **`id`**: Auto-assigned on creation (1-indexed, equals array length + 1)
- **`title`**: User-provided string
- **`done`**: Boolean flag (false on creation, set to true by `complete_task()`)

IDs persist even after deletion; deleting task 2 does not renumber task 3.

### Internal Helpers

- **`_load(path)`** — Reads JSON from disk; returns `[]` if file missing
- **`_save(tasks, path)`** — Writes JSON to disk with 2-space indent, UTF-8 encoding

## Development Workflow

### Branch Strategy

- **Default branch:** `main`
- **Feature branches:** `claude/<description>-<id>` for AI-driven changes; `feat/<description>` for manual work
- Never push directly to `main` — always open a pull request
- Open PRs as **draft** until ready for review

### Pre-Commit Checklist

Before every commit, run in sequence:

```bash
python -m ruff check --fix src/ tests/   # Auto-fix style issues
python -m pytest                         # All tests must pass
git status                               # Review what's staged
```

If lint check or tests fail, fix and re-test. Do not commit incomplete work.

### Commit Conventions

Use lowercase imperative tense; be specific about what changed:

```
add due-date field to tasks
fix complete_task not persisting changes to disk
refactor: extract _load/_save helper functions
```

Avoid: "fix stuff", "update code", "WIP". Link to issue numbers only if relevant to the commit message (e.g., "fixes #42").

### Pull Request Template

- **Title:** Under 70 characters, imperative tense
- **Body:** 
  - Brief bullet-point summary of changes
  - Test plan: concise checklist of what you tested
  - Example:
    ```
    - Added `due` field to task schema
    - Updated `add_task()` to accept optional due date
    - Tests cover both with-and-without due date cases
    
    ## Test Plan
    - [x] `pytest` passes (6/6 tests)
    - [x] New field is optional (backwards compatible)
    - [x] CLI accepts `--due` flag
    ```

## Implementation Patterns

### Testing

- Use `tmp_path` pytest fixture for file I/O tests — ensures isolation, no disk pollution
- Pass `path` explicitly to all functions; never mock or replace `DEFAULT_PATH` in tests
- Example:
  ```python
  def test_add_task(store):  # store is tmp_path / "tasks.json"
      task = add_task("Buy milk", path=store)
      assert task["id"] == 1
  ```

### Error Handling

Minimal, by design:

- `list_tasks()` returns empty list if file missing (graceful degradation)
- `complete_task()` and `delete_task()` return `None`/`False` on missing ID; caller decides whether to error
- CLI prints to `stderr` and returns exit code 1 on user error
- No exceptions for expected conditions (missing file, missing ID)

### Naming

- Function names: lowercase with underscores (`add_task`, `complete_task`)
- Private functions: underscore prefix (`_load`, `_save`)
- Variables: lowercase, descriptive (`task`, `tasks`, `store`)
- Avoid abbreviations; prefer clarity over brevity

## AI Assistant Guidelines

### What to do

- **Always run tests & lint before reporting a task complete:**
  ```bash
  python -m ruff check --fix src/ tests/ && python -m pytest
  ```
- Keep business logic in `core.py`, user-facing code in `cli.py`
- Pass `path` explicitly in all core function calls; never rely on `DEFAULT_PATH` in test code
- Test both happy path and edge cases (missing tasks, empty list, etc.)
- Use pytest fixtures (`tmp_path`) for file I/O isolation
- Update this file when project structure or conventions change
- Commit work regularly in logical chunks; don't batch unrelated changes

### What to avoid

- **Do not** add dependencies without explicit reason; stdlib-first philosophy
- **Do not** add comments that merely restate what the code already says (e.g., `# increment id` above `id += 1`)
- **Do not** push directly to `main`; always use feature branches and PRs
- **Do not** commit `~/.tasks.json` or user data files (covered by `.gitignore`)
- **Do not** add global state, singletons, or mutable module-level variables to `core.py`
- **Do not** perform I/O in core functions; keep them pure (accept path, return data)
- **Do not** add error handling for conditions that can't happen (e.g., "what if JSON parsing fails on data we wrote ourselves?")
- **Do not** refactor or optimize without a specific bug/feature request; three similar lines is acceptable

### Code Review Checklist

When reviewing changes:
- Are functions in the right module (business logic in `core.py`, CLI in `cli.py`)?
- Are all core functions tested with `tmp_path` isolation?
- Do new core functions accept `path` as an explicit parameter?
- Does the code follow naming conventions and imperative commit messages?
- Are tests passing and is linting clean?
- Are there unnecessary comments or overly complex logic?

## Extension Points (Future)

If the project evolves, consider these patterns:

- **Task priorities/due dates:** Add fields to task dict, update schema, adjust list output
- **Filtering:** Add `--filter` argument to CLI; pass to new filter function in core
- **Config file:** Extend `DEFAULT_PATH` logic; store both data and settings
- **Multiple backends:** Parameterize `_load()` and `_save()` with backend class or protocol
- **Concurrency:** Current JSON store is not concurrent-safe; add file locking if needed

**Do not implement** any of these without an explicit feature request. Avoid premature abstraction.

## Security & Assumptions

- The CLI only reads/writes a local JSON file — no network, no subprocess calls, no shell evaluation
- Task titles are user-supplied but only stored locally; no injection risk
- If the project ever adds network features or untrusted input processing, add validation at system boundaries
- File permissions: `.tasks.json` is created with default umask; if sensitivity increases, explicitly set mode `0o600`

## Troubleshooting

| Issue | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'tasks'` | Package not installed | Run `pip install -e .` |
| Tests fail with "file already exists" | `pytest` cache or leftover files | Delete `.pytest_cache` or run `rm -rf .pytest_cache .ruff_cache` |
| `ruff` errors after changes | Linting rules not applied | Run `python -m ruff check --fix src/ tests/` |
| Task IDs not sequential after deletes | Expected behavior | IDs are permanent; deletion leaves gaps |
| `~/.tasks.json` corrupted or missing | Manual edit or disk error | Delete file; next `tasks add` creates fresh store |
