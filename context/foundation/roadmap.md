# Roadmap

Small steps; each milestone is useful on its own. Dates are targets, not promises: they assume 2–3 evenings of work a week, and when a milestone slips, the later targets move with it (set on 2026-12-07). M9 and M10 get dates when M8 closes, because they depend on the MVP scope agreed there.

| # | Milestone | Target | Status |
|---|-----------|--------|--------|
| M1 | anki-bridge sync server runs locally, `test` profiles sync both ways | 2026-12-04 | **done** (2026-12-04) |
| M2 | anki-bridge MCP read-only, locally, with GitHub OAuth | 2026-12-10 | **done** (2026-12-08): seven read tools, merged and pushed; the working copy syncs no media until the write tools (bridge phase 6) |
| M3 | Images in CI, deployed to the VPS, reachable over HTTPS | 2026-12-17 | **done** (2026-12-08): CI tests, smoke-tests and pushes both images to GHCR; the VPS runs bridge `6158aba` by full SHA (the bridge repo uses SHA-256 commit ids); the `test` profile syncs, `/mcp` without a token answers 401; the server holds only `test` until the nightly dump (M4) |
| M4 | Real collection moved to own sync server; connector added in claude.ai | 2026-12-23 | **done** (2026-12-14): infra C1 done (2026-12-08): nightly dump at 03:05 into staging, checked with the anki package, in the weekly off-site copy; timer runs 2026-12-09 and 2026-12-10 checked; go / no-go 2026-12-10: go; **switched 2026-12-12**: 567 notes on the own server (dump right after: 567, integrity ok), connector added, local MCP removed, M4 skill pasted, phone works with the computer off, scheduled-task test with the connector passed. desktop and AnkiDroid synced daily without a full-sync prompt (confirmed 2026-12-14) |
| M5 | Write tools + audio; backups and monitoring | 2026-12-17 (moved up on 2026-12-13 for the M6 switch) | **done** (2026-12-14): bridge phase 6 merged to `main` (2026-12-11, PRs #10 and #11): write tools, media sync with a guard against deleting media, `record_audio` with `eleven_v4`, the deferred stats fields; implementation reviewed, local manual checks passed; **deployed 2026-12-13** after the first nightly backup of the real collection: cards of both note types added with audio from the phone, duplicate skipped, `week_stats` returns `mature`, `by_deck`, `by_note_type`, and the summary shows its 7th tile. Bridge phase 7 done in the repo (2026-12-13, PR #12, `bridge/context/archive/2026-12-13-m5-operations/`): `docs/operations.md` and `scripts/restore-collection.sh`, with the smoke test proving dump → restore → new client download; not deployed. Per-call recording limit checked 2026-12-14: one call on 13 notes recorded 10 and reported 3 remaining; change archived as `bridge/context/archive/2026-12-14-m5-write-tools-audio/`. Review follow-ups F5, F7, F8 and F9 fixed and deployed on 2026-12-14 (PR #13, `bridge/context/archive/2026-12-14-m5-review-fixes/`): `record_audio` replaces only earlier ElevenLabs recordings, skips notes without audio text so `remaining` reaches 0, caps the text at 500 characters; cloze text is escaped. Follow-ups F6 and F10 done and deployed on 2026-12-14 (PR #14, `bridge/context/archive/2026-12-14-m5-followups-f6-f10/`): `add_cards` reads the collection once per call instead of once per card (50 cards at 3,000 synthetic notes: 16 s → 2 s), plus tests for five behaviours that had none; a normal batch from the phone behaves as before. All phase 6 review follow-ups are closed. Infra C2 done (2026-12-11): Backrest plan for the anki dump at 03:20, backup check at 03:45, restore test passed against the Backrest repository, checks green on the nights of 2026-12-10 and 2026-12-11. Infra D done (2026-12-10): uptime checks `site-anki` (`/health` 200, also fails when the sync server is down) and `auth-anki-mcp` (`/mcp` without a token 401), alarm test passed on ntfy; Bugsink for `anki-mcp` deferred until after bridge phase 6 |
| M6 | Scheduled tasks: today's phrases every weekday, weekly summary on Friday | 2027-01-08 (was 2026-12-25) | switch Sunday 2027-01-03 (moved back from 2026-12-20 on 2026-12-18: after the holidays); go / no-go Thursday 2026-12-31 with the tracker draft rebuilt on the live version; fallback 2027-01-10 ([transitions.md](transitions.md)) |
| M7 | anki-bridge v1.0.0, showable README | 2027-01-17 | |
| M8 | App spec agreed: MVP scope, data model, migration from the tracker | start when the entry rule below holds (not before ~2027-02-08), target 2 weeks after the start | |
| M9 | App MVP: today's plan, daily log, mistakes, "5 do użycia", import of the tracker backup, MCP for Claude | set when M8 closes | |
| M10 | App replaces the tracker; anki-bridge REST adapter for the app | set when M8 closes | |

## Rules

- The tracker stays in use until M10. Nothing in the learning routine changes before the related milestone is done.
- **Entry rule for M8:** M6 has run for 3 weeks, etap 2 is written and has been in use for at least 2 weeks, and the routine's rules have not changed (no new plan version) in those 2 weeks. Reason: etap 1 ends with the checkpoint on Friday 2027-01-22 and etap 2 changes the routine; an app specified on a routine that is about to change (v2 to v5 took four weeks) would be specified twice.
- **Docs freeze until M4 closes:** no new foundation docs or sections; only fixes, status notes and what a milestone's "Done when" needs. Code catches up with the plans first.
- **Real data before backups never:** the real collection moves to the server only with a nightly dump running (M4), and tools that change it are deployed only with tested backups and monitoring (M5).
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
- **Change:** `bridge/context/archive/2026-12-07-m2-mcp-readonly/` (scope in its `change.md`).
- **Done when:** tests pass; `daily_phrases` on a local copy of the real collection gives a sensible list (the copy never leaves the machine); a request without a token gets 401; cloze notes (`Luka + Audio`) are read correctly and sentence cards give their key phrase, not the whole sentence (contract as settled by the umbrella's `skills-audit`); a "full sync required" on the MCP working copy recovers by itself when the copy holds nothing unsynced; the work is committed and merged in `bridge`. Left for M5 (bridge phase 6): `week_stats` `minutes_per_day`, `mature`, `by_deck`, `by_note_type`; `today_status` `forecast` and `studied`.

### M3. Images in CI, deployed to the VPS

- **Phases:** bridge 3; infra A–B.
- **Change:** `bridge/context/archive/2026-12-08-m3-images-deploy/` (scope and deviations in its `change.md`); deployment in the infra plan, phases A–B, and `infra/docs/anki-bridge.md`.
- **Done when:** CI is green and both images are public on GHCR; the stack on the VPS runs a commit-SHA tag (not `latest`) and starts from the images with only `.env` and an override file; a dump from `scripts/dump-collection.sh` opens in Anki; the `test` profile syncs with the public sync endpoint; the public MCP endpoint without a token answers 401; memory use is measured and recorded in infra.

### M4. Real collection on own sync server, connector in claude.ai

- **Phases:** bridge 4–5; infra C1 (nightly dump, before the switch); connector and skill by the switch-day checklist in [transitions.md](transitions.md).
- **Done when:** the switch went ahead on the go / no-go in [transitions.md](transitions.md) with the nightly dump already running; desktop and AnkiDroid sync daily with the own server for a few days without a full-sync prompt; Claude on the phone gets today's phrases with the computer off; the skill `slowa-dnia-anki` uses `daily_phrases` and `week_stats` (the M4 draft in `claude/drafts/`); the local stdio Anki MCP server is removed from Claude desktop. The AnkiWeb account stays as a fallback until M7, unsynced ([transitions.md](transitions.md)).

### M5. Write tools, audio, backups, monitoring

- **Phases:** bridge 6–7; infra C2–D.
- **Order:** backups (infra C2) and monitoring (D) are green before the write tools are deployed; they are the first tools that change the real collection.
- **Done when:** after a voice conversation on the phone, "dodaj karty do Anki" adds cards of both note types (basic and cloze), skips a known duplicate, and the new cards play ElevenLabs audio after the next sync; a restore of the newest backup into a throwaway sync server lets the `test` profile sync; backup checks are green for 2 days; uptime checks watch `/health` (200) and `/mcp` without a token (401); `record_audio` stops at its per-call limit; `week_stats` returns the fields left from M2 and the summary shows its 7th tile.

### M6. Scheduled tasks

- **Phases:** none in a repo plan; scheduled tasks and the tracker republish by the switch-day checklist in [transitions.md](transitions.md).
- **Done when:** on a Monday at 5:45 today's phrases are in the tracker and nothing was opened on the computer; on Friday the weekly summary (`ankiStats`) is in the tracker without being asked for; the tracker is republished with thin Anki prompts ([claude.md](claude.md), "Prompts from the tracker") and its "Zasady" tab no longer lists imports or the local ElevenLabs script; "5 do użycia" warns when the proposals are not from today.

### M7. anki-bridge v1.0.0

- **Phases:** bridge 8 (after 2 weeks of stable use).
- **Done when:** a stranger understands the project from the README in 2 minutes and runs the dev stack with one command; `v1.0.0` is released with a changelog; demo material uses synthetic data only; the AnkiWeb fallback from M4 ends.

### M8. App spec agreed

- **Where:** `context/foundation/app/` here; then `/10x-shape` → `/10x-prd` (see `workflow.md`).
- **Starts:** when the entry rule under "Rules" holds.
- **Done when:** the open questions in `app/README.md` have answers (as decisions where they change the architecture); the MVP scope, data model and migration path from the tracker backup are written down; M9 and M10 have target dates.

### M9. App MVP

- **Where:** app repo.
- **Done when:** the app runs on the VPS; the tracker backup imports into it; a full day of the routine (Today, daily log, mistakes, "5 do użycia" with proposals from anki-bridge) works on the phone and the desktop; Claude reads and writes the app's data through its MCP. The tracker is still the primary tool.

### M10. App replaces the tracker

- **Where:** app + bridge (REST contract recorded as a decision here first).
- **Done when:** 4 weeks of parallel use with the tracker are behind ([transitions.md](transitions.md)); the app uses anki-bridge over REST and stores note ids linked to mistakes; Claude and the scheduled tasks write to the app's MCP instead of the artifact database; the final tracker backup is imported and the tracker is read-only; anki-bridge's passive group is off (`PASSIVE_N=0`) once the app proposes known-but-unused phrases from its own history ([app/README.md](app/README.md)).
