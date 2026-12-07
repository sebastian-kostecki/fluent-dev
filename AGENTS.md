# Repository Guidelines

`fluent-dev` is the documentation-only umbrella repo for an English-learning system: Anki, the anki-bridge MCP server, a tracker that becomes a web app, and Claude. Code lives in sub-repos cloned beside the docs. `@CLAUDE.md` is authoritative; this file condenses it.

## Hard rules

- Commit in the repo whose files you change. `bridge/`, `app/` and `infra/` are separate git repos ignored here (`@.gitignore`); never commit their content to this repo.
- `bridge` is public. Never put this repo's docs, learning data, tracker or user ids, or anything from `infra/` (domains, hosts, paths, secrets) into it; describe deployment generically ("the VPS").
- Before changing a sub-repo, read its own `CLAUDE.md` and plans; they win there. In `infra`, touch only what the current change needs.
- Respect the boundary rules in `@context/foundation/architecture.md`; ask the owner before crossing one.
- Card rules live in bridge only (decision 0005); a skill or doc that restates one is a bug.
- Never commit `*.anki2`, `*.apkg`, `.env` or tracker backups (`angielski-kopia-*.json`).
- Write docs and comments in English.

## Project structure

- `context/foundation/`: living docs (architecture, roadmap, workflow, tracker, glossary, transitions, `app/` spec); `decisions/NNNN-kebab-title.md` holds decisions.
- `context/changes/<change-id>/`: in-flight docs and cross-repo work; finished changes go to `context/archive/`.
- `claude/skills/`: skill texts running in claude.ai today, edited here first and then pasted; `claude/drafts/`: texts for a later milestone (`@claude/drafts/README.md`).
- `repos.txt`: the sub-repos `scripts/clone.sh` manages.

## Commands

- `./scripts/clone.sh`: clone missing sub-repos, fast-forward existing ones.
- `git -C bridge <cmd>` or `(cd bridge && <cmd>)`: run git, tests and builds inside a sub-repo while the cwd stays the umbrella. `infra` uses `master`, the others `main`.
- `10x sync --tool claude-code --lang pl --no-course-rules`: refresh the local 10x skills (`.claude/` is git-excluded).

## Workflow

Follow `@context/foundation/workflow.md`. 10x skills resolve `context/` from the cwd, so place each change explicitly: sub-repo code in `bridge/context/changes/` (or `app/`), docs and decisions in this repo's `context/changes/`. Ask when the target repo is unclear.

## Decisions and commits

- A change to architecture adds a file to `context/foundation/decisions/` with the next number: context, decision, consequences.
- Commit messages here follow `docs: <lowercase summary>` or `docs(<area>): ...`. Sub-repo branches are named after the change (`m2-...`).
