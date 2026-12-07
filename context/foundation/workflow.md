# Workflow

How work moves from the roadmap to commits. Claude Code runs from the umbrella (`fluent-dev/`) so it sees all repos; see the "Working on sub-repos from here" rules in `CLAUDE.md`.

## Three levels of planning

Each level has one home. Do not duplicate a level elsewhere (no `/10x-roadmap` inside `bridge`: the roadmap lives here).

| Level | What | Where |
|-------|------|-------|
| System | Milestones M1–M10, boundaries, decisions | `context/foundation/roadmap.md`, `architecture.md`, `decisions/` |
| Repo | Phases and contracts of one project | `bridge/context/2026-12-04-anki-bridge-plan.md`; for the app, its PRD (from M8) |
| Change | Research, plan, reviews of one piece of work | `<repo>/context/changes/<change-id>/` (10x flow) |

Where a change folder goes:

- Code in a sub-repo → `bridge/context/changes/` or `app/context/changes/`.
- Docs, decisions, cross-repo contracts → `context/changes/` here.

10x skills resolve `context/` from the cwd (the umbrella), so name the target repo when starting a change.

## The loop for one milestone

1. **Pick:** read `context/foundation/roadmap.md`; take the next milestone.
2. **`/10x-new <change-id>`** in the target repo, e.g. `bridge` + `m2-mcp-readonly`. Point `change.md` at the matching phase of the repo plan.
3. **`/10x-research`:** what already exists in the code, what is missing. Keep it short when the repo plan already defines the contracts.
4. **`/10x-plan` → `/10x-plan-review`:** turn the phase into concrete steps with success criteria in `plan.md`.
5. **`/clear`**, then **`/10x-tdd`** for logic (e.g. `daily_phrases` rules) or **`/10x-implement`** for config, Docker and wiring. Implementation starts from `plan.md` with a clean context.
6. **`/10x-impl-review`**, then commit in the sub-repo on a branch named after the change (`m2-...`) and merge to `main`.
7. **`/10x-archive`**, then here: the milestone's status note in the roadmap (date, what changed) and, if the architecture changed, a new file in `context/foundation/decisions/`.

One change per session. A recurring bug class or pitfall → `/10x-lesson` (writes the repo's `context/foundation/lessons.md`, read by later reviews and implementations).

## Kinds of work

| Kind | Milestones | How |
|------|------------|-----|
| Code in `bridge` | M2, M3, M5, M7 | Full loop |
| Manual steps (moving the collection, the claude.ai connector and skill, scheduled tasks, the tracker republish) | M4, M5, M6 | Switch-day checklists in `context/foundation/transitions.md`, or `/wizard`; no 10x chain |
| Infra (Traefik, deploy, backups, monitoring) | M3, M4, M5 | In `infra/` (symlink to `kostecki-dev-infra`); its plans live in `infra/docs/superpowers/plans/` |
| Cross-repo (REST between app and bridge) | M10 | Decision with the contract here first, then one change per repo |
| App | M8 onward | After M6 has run for a few weeks: `/10x-shape` from `context/foundation/app/README.md` → `/10x-prd` → `/10x-bootstrapper` (stack already chosen: Laravel + Inertia + Vue) → the loop |

## Keeping the 10x skills current

Skills are local only (`.claude/` is in `.git/info/exclude`). Update with:

```bash
10x sync --tool claude-code --lang pl --no-course-rules
```

## Public `bridge`

`bridge/context/` (plans, research, reviews) is committed and public: the 10x process is part of the portfolio. Nothing private goes there: no personal learning data, domains, hosts, VPS paths, secrets, or content from this repo or `infra/`. Write about deployment generically ("the VPS", "the reverse proxy").
