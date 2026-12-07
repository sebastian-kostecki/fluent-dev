# fluent-dev: context for Claude Code

You are in an umbrella repo. It contains **documentation only**; `bridge/`, `app/` and `infra/` are separate git repositories cloned by `scripts/clone.sh` and ignored here. On the owner's machine `infra/` is a symlink to `../kostecki-dev-infra` (one working copy).

## Rules

- Commit in the repo whose files you change. Never commit `bridge/`, `app/` or `infra/` content to this repo, and never copy this repo's private docs or anything from `infra/` (domains, hosts, paths, secrets) into `bridge/` (it is public).
- Before changing code in a sub-repo, read that repo's own `CLAUDE.md` and plans; they win for that repo.
- Docs and comments in English. The owner reads Polish and English.
- Respect the boundaries in [context/foundation/architecture.md](context/foundation/architecture.md). If a change needs to cross one, stop and ask.
- Record decisions that change architecture as a new file in `context/foundation/decisions/` (next number, short: context, decision, consequences).

## Working on sub-repos from here

Development of `bridge/`, `app/` and `infra/` happens from this umbrella directory, so Claude's cwd is the umbrella, not the sub-repo.

- 10x skills (`/10x-new`, `/10x-research`, `/10x-plan`, `/10x-implement`, `/10x-impl-review`, `/10x-archive`, `/10x-status`, ...) write and read `context/` relative to the cwd, i.e. the umbrella. Put each change where its files live:
  - code in a sub-repo → that repo's `context/` (`bridge/context/changes/...`, `app/context/...`);
  - docs, decisions, cross-repo contracts → this repo's `context/changes/`.
  If it is unclear which repo a change belongs to, ask. `/10x-status` must check every `context/changes/` (umbrella and sub-repos).
- Full workflow (planning levels, the per-milestone loop): `context/foundation/workflow.md`.
- Run git, tests, linters and build commands inside the sub-repo: `git -C bridge ...`, `(cd bridge && ...)`. `infra` uses `master`, the others `main`.
- `infra` hosts other apps too; touch only what the current change needs.
- Claude Code loads only this repo's `.claude/settings.json`. Hooks or permissions defined in a sub-repo's `.claude/` do not apply here; if a sub-repo gets hooks, mirror them in this repo's settings.

## The system in one paragraph

Anki (desktop, AnkiDroid, own sync server) holds cards and review history. **anki-bridge** is the only programmatic way to cards (MCP for Claude now, REST for the app later); it stores nothing of its own. The **tracker** (today a Claude artifact, later the **app**) owns the plan, daily log, mistakes, gotowce, "5 do użycia" and overused words. **Claude** runs conversations, corrections and scheduled tasks and stores no state of its own. **kostecki-dev-infra** hosts everything.

## Where things are

- Architecture and boundaries: `context/foundation/architecture.md`
- Milestones: `context/foundation/roadmap.md`
- Workflow: `context/foundation/workflow.md`
- Decisions: `context/foundation/decisions/`
- Tracker today (prototype, its data and how Claude uses it): `context/foundation/tracker.md`
- Claude inventory (skills, scheduled tasks, connectors): `context/foundation/claude.md`; skill texts: `claude/skills/` (in use) and `claude/drafts/` (for a later milestone), private: tracker and user ids
- Glossary of the learning routine: `context/foundation/glossary.md`
- Routine switches and rollback (M4, M6, M10): `context/foundation/transitions.md`
- App spec draft: `context/foundation/app/README.md`
- anki-bridge plan: `bridge/context/2026-12-04-anki-bridge-plan.md` (on branch `m2-mcp-readonly` in `bridge` until merged)
- Deployment plan: `infra/docs/superpowers/plans/2026-12-04-anki-bridge-deploy.md` (on branch `docs/anki-bridge-deploy-plan` in `infra` until merged)
