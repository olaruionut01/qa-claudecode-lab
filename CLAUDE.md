# qa-claudecode-lab

Public QA automation learning project: Playwright Python + Claude Code, on Windows.

## Rules
- Use `uv` only (`uv run pytest`, `uv run ruff`, `uv add`). Never use pip or global Python.
- Never read, print or commit `.env` or any secret.
- Public repo: no credentials, tokens, personal data, emails or internal URLs in code, commits, PRs or issues.
- Work on feature branches, never directly on `main`. Never force push.
- Commits use Conventional Commits: `type(scope): summary` (feat, fix, test, docs, chore, refactor, ci).
- Ask before `git push`, `gh pr create` or `gh issue create`.
- Every change goes through a PR. Open PRs, but never merge them; the user merges.

## Folder structure
- `app/` – (planned) TaskFlow FastAPI application under test
- `qa/` – (planned) Playwright/Pytest test framework
- `docs/` – project notes
- `.claude/` – Claude Code settings
