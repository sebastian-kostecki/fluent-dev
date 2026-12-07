# 0003. 10x context layout and working from the umbrella

**Date:** 2026-12-07
**Status:** accepted

## Context

Work follows the 10xDevs skill chain (`/10x-new` → research → plan → implement → review → archive). The skills expect a `context/` directory (`changes/`, `archive/`, `foundation/`) relative to the cwd. The owner wants one Claude Code session that sees the docs and all sub-repos at once.

## Decision

- Claude Code runs from the umbrella. Code changes still live in the sub-repo's own `context/changes/` (`bridge/context/...`, `app/context/...`).
- The umbrella adopts the same layout: `docs/` moves to `context/foundation/` (architecture, roadmap, workflow, decisions, app spec). Cross-cutting changes (docs, decisions, contracts between repos) use `context/changes/` here.
- 10x skills are installed locally and never committed (`.git/info/exclude`).

## Consequences

- One layout in every repo; the skills find foundation docs where they expect them.
- Skills resolve `context/` from the cwd, so each change must name its target repo; `CLAUDE.md` says so.
- Settings and hooks from a sub-repo's `.claude/` do not load from the umbrella; they must be mirrored here if they appear.
