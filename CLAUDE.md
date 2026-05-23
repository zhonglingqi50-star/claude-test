# CLAUDE.md

This file provides guidance to AI assistants (Claude Code and similar tools) working in this repository.

## Repository Overview

**Name:** claude-test
**Owner:** zhonglingqi50-star
**Purpose:** A test/sandbox repository for experimenting with Claude Code workflows, AI-assisted development, and GitHub integrations.

This repository is currently in its initial state. As code is added, update this file to reflect the actual project structure, stack, and conventions.

## Repository Structure

```
claude-test/
├── CLAUDE.md          # This file — AI assistant guidance
└── (project files)    # To be added as the project evolves
```

## Development Workflow

### Branch Strategy

- **Default branch:** `main`
- **Feature branches:** `claude/<description>-<id>` for AI-driven changes; `feat/<description>` for manual feature work
- **Never push directly to `main`** — always open a pull request

### Commit Conventions

Use concise, imperative commit messages:
```
add user authentication module
fix null pointer in payment handler
refactor: extract validation logic into helpers
```

Include a blank line before the session URL when commits are made via Claude Code.

### Pull Requests

- Open as **draft** until ready for review
- Title: under 70 characters, imperative mood
- Body: brief summary bullets + a test plan checklist

## Git Operations

```bash
# Create and switch to a new feature branch
git checkout -b feat/my-feature

# Push and set upstream
git push -u origin feat/my-feature

# View branch status
git log --oneline -10
git status
```

## Code Conventions

As the codebase grows, document language/framework-specific conventions here. Typical things to capture:

- **Formatting:** linter/formatter commands (e.g. `npm run lint`, `ruff format .`)
- **Testing:** how to run the test suite (e.g. `pytest`, `npm test`)
- **Type checking:** static analysis commands (e.g. `mypy .`, `tsc --noEmit`)
- **Dependencies:** how to install (e.g. `pip install -r requirements.txt`, `npm ci`)

## AI Assistant Guidelines

### What to do

- Read this file at the start of every session for current conventions
- Prefer editing existing files over creating new ones
- Keep commits atomic and focused on a single change
- Open a draft PR after every push to a feature branch
- Update this CLAUDE.md whenever the project structure or conventions change materially

### What to avoid

- Do not push to `main` directly
- Do not add speculative features or abstractions beyond what is asked
- Do not add comments that restate what the code already says
- Do not introduce dependencies without a clear reason
- Do not commit secrets, credentials, or `.env` files

### Security

- Validate inputs at system boundaries (user input, external APIs)
- Never expose credentials in code or commit history
- Follow OWASP top-10 guidance when building web-facing features

## Updating This File

When the project evolves, update this file to reflect:
1. New top-level directories and their purpose
2. The tech stack (language, framework, database)
3. How to run, build, test, and lint the project
4. Any domain-specific conventions or gotchas

Keep this file concise — it is read at the start of every AI session, so brevity aids clarity.
