# Learning Log

## Date
2026-12-07

## What I tried
Set up the initial project configuration with Claude Code: `.gitignore`, `.gitattributes`, `CLAUDE.md`, `.claude/settings.json` and this log, on the `chore/project-setup` branch.

## What I learned
- `.claude/settings.json` has three permission lists: `allow` runs without prompting, `ask` needs my approval, `deny` is always blocked.
- Deny wins over ask, so `git push` asks for approval but `git push --force` is blocked.
- Bash and PowerShell are separate tools, so every rule needs both a `Bash(...)` and a `PowerShell(...)` version.
- In Windows PowerShell 5.1, `curl` and `wget` are aliases for `Invoke-WebRequest`, so blocking only the aliases is not enough.
- `Read(.env)` blocks `.env` but not `.env.example`, and `.gitignore` keeps `.env` out of Git.
