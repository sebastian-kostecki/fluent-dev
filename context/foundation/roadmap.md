# Roadmap

Small steps; each milestone is useful on its own. Dates are targets, not promises: they assume 2–3 evenings of work a week, and when a milestone slips, the later targets move with it (set on 2026-12-07). M9 and M10 get dates when M8 closes, because they depend on the MVP scope agreed there.

| # | Milestone | Target | Status |
|---|-----------|--------|--------|
| M1 | anki-bridge sync server runs locally, `test` profiles sync both ways | 2026-12-04 | **done** (2026-12-04) |
| M2 | anki-bridge MCP read-only, locally, with GitHub OAuth | 2026-12-10 | in progress (since 2026-12-07) |
| M3 | Images in CI, deployed to the VPS, reachable over HTTPS | 2026-12-17 | |
| M4 | Real collection moved to own sync server; connector added in claude.ai | 2026-12-23 | |
| M5 | Write tools + audio; backups and monitoring | 2027-01-03 | |
| M6 | Scheduled tasks: today's phrases every weekday, weekly summary on Friday | 2027-01-08 | |
| M7 | anki-bridge v1.0.0, showable README | 2027-01-17 | |
| M8 | App spec agreed: MVP scope, data model, migration from the tracker | start ~2027-01-29, target 2027-02-12 | |
| M9 | App MVP: today's plan, daily log, mistakes, "5 do użycia", import of the tracker backup, MCP for Claude | set when M8 closes | |
| M10 | App replaces the tracker; anki-bridge REST adapter for the app | set when M8 closes | |

## Rules

- The tracker stays in use until M10. Nothing in the learning routine changes before the related milestone is done.
- Start M8 only after M6 works for a few weeks: the routine should settle before it becomes an app.
- Each milestone ends with a short note in the status column (date, what changed).
- Switches of the daily routine (M4, M6, M10) follow [transitions.md](transitions.md): on a weekend, with a way back.
- A milestone is done when every "Done when" line below holds, not when the code is merged.

## Milestones in detail

Phase numbers refer to two repo plans. Both live in sub-repos, so the links work after `scripts/clone.sh`:

- bridge plan: [`bridge/context/2026-12-04-anki-bridge-plan.md`](../../bridge/context/2026-12-04-anki-bridge-plan.md) (public; phases 0–8)
- infra plan: [`infra/docs/superpowers/plans/2026-12-04-anki-bridge-deploy.md`](../../infra/docs/superpowers/plans/2026-12-04-anki-bridge-deploy.md) (private; phases A–E)

### M1. Sync server, locally

- **Phases:** bridge 0–1.
- **Done when:** the `test` profile syncs cards and media both ways with the local sync server, also after `docker compose down && up`.

### M2. MCP server, read-only, locally

- **Phases:** bridge 2.
- **Change:** `bridge/context/changes/m2-mcp-readonly/`.
- **Done when:** tests pass; `daily_phrases` on a local copy of the real collection gives a sensible list (the copy never leaves the machine); a request without a token gets 401; cloze notes (`Luka + Audio`) are read correctly and sentence cards give their key phrase, not the whole sentence (contract as settled by the umbrella's `skills-audit`); the work is committed and merged in `bridge`.

### M3. Images in CI, deployed to the VPS

- **Phases:** bridge 3; infra A–B.
- **Done when:** CI is green and both images are public on GHCR; the stack on the VPS starts from the images with only `.env` and an override file; the `test` profile syncs with the public sync endpoint; the public MCP endpoint without a token answers 401; memory use is measured and recorded in infra.

### M4. Real collection on own sync server, connector in claude.ai

- **Phases:** bridge 4–5; infra E (connector part and the skill).
- **Done when:** desktop and AnkiDroid sync daily with the own server for a few days without a full-sync prompt; Claude on the phone gets today's phrases with the computer off; the skill `slowa-dnia-anki` uses `daily_phrases` and `week_stats` (the M4 draft in `claude/drafts/`); the local stdio Anki MCP server is removed from Claude desktop. The AnkiWeb account stays as a fallback until M7, unsynced ([transitions.md](transitions.md)).

### M5. Write tools, audio, backups, monitoring

- **Phases:** bridge 6–7; infra C–D.
- **Done when:** after a voice conversation on the phone, "dodaj karty do Anki" adds cards of both note types (basic and cloze), skips a known duplicate, and the new cards play ElevenLabs audio after the next sync; a restore of the newest backup into a throwaway sync server lets the `test` profile sync; backup checks are green for 2 days; uptime checks watch `/health` (200) and `/mcp` without a token (401).

### M6. Scheduled tasks

- **Phases:** infra E (scheduled tasks; tracker republish).
- **Done when:** on a Monday at 5:45 today's phrases are in the tracker and nothing was opened on the computer; on Friday the weekly summary (`ankiStats`) is in the tracker without being asked for; the tracker is republished with thin Anki prompts ([claude.md](claude.md), "Prompts from the tracker") and its "Zasady" tab no longer lists imports or the local ElevenLabs script.

### M7. anki-bridge v1.0.0

- **Phases:** bridge 8 (after 2 weeks of stable use).
- **Done when:** a stranger understands the project from the README in 2 minutes and runs the dev stack with one command; `v1.0.0` is released with a changelog; demo material uses synthetic data only; the AnkiWeb fallback from M4 ends.

### M8. App spec agreed

- **Where:** `context/foundation/app/` here; then `/10x-shape` → `/10x-prd` (see `workflow.md`).
- **Done when:** the open questions in `app/README.md` have answers (as decisions where they change the architecture); the MVP scope, data model and migration path from the tracker backup are written down; M9 and M10 have target dates.

### M9. App MVP

- **Where:** app repo.
- **Done when:** the app runs on the VPS; the tracker backup imports into it; a full day of the routine (Today, daily log, mistakes, "5 do użycia" with proposals from anki-bridge) works on the phone and the desktop; Claude reads and writes the app's data through its MCP. The tracker is still the primary tool.

### M10. App replaces the tracker

- **Where:** app + bridge (REST contract recorded as a decision here first).
- **Done when:** 4 weeks of parallel use with the tracker are behind ([transitions.md](transitions.md)); the app uses anki-bridge over REST and stores note ids linked to mistakes; Claude and the scheduled tasks write to the app's MCP instead of the artifact database; the final tracker backup is imported and the tracker is read-only.
