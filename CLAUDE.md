# fluent-dev: context for Claude Code

You are in an umbrella repo. It contains **documentation only**; `bridge/` and `app/` are separate git repositories cloned by `scripts/clone.sh` and ignored here.

## Rules

- Commit in the repo whose files you change. Never commit `bridge/` or `app/` content to this repo, and never copy this repo's private docs into `bridge/` (it is public).
- Before changing code in a sub-repo, read that repo's own `CLAUDE.md` and plans; they win for that repo.
- Docs and comments in English. The owner reads Polish and English.
- Respect the boundaries in [docs/architecture.md](docs/architecture.md). If a change needs to cross one, stop and ask.
- Record decisions that change architecture as a new file in `docs/decisions/` (next number, short: context, decision, consequences).

## The system in one paragraph

Anki (desktop, AnkiDroid, own sync server) holds cards and review history. **anki-bridge** is the only programmatic way to cards (MCP for Claude now, REST for the app later); it stores nothing of its own. The **tracker** (today a Claude artifact, later the **app**) owns the plan, daily log, mistakes, gotowce, "5 do użycia" and overused words. **Claude** runs conversations, corrections and scheduled tasks and stores no state of its own. **kostecki-dev-infra** hosts everything.

## Where things are

- Architecture and boundaries: `docs/architecture.md`
- Milestones: `docs/roadmap.md`
- App spec draft: `docs/app/README.md`
- anki-bridge plan: `bridge/docs/superpowers/plans/2026-12-04-anki-bridge-plan.md`
- Deployment plan: `kostecki-dev-infra/docs/superpowers/plans/2026-12-04-anki-bridge-deploy.md` (separate private repo, not cloned here)
