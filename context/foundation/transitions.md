# Transitions

What changes in the owner's daily routine at M4, M6 and M10, and how to go back. Milestones and targets: [roadmap.md](roadmap.md); terms: [glossary.md](glossary.md).

## When to switch

- On a weekend: M4 on a Saturday morning; M6 and M10 on a Sunday (the free day), so Monday starts the new way together with a new gotowiec.
- Never on a Friday (karta zamienników, weekly summary) or on a checkpoint day (e.g. Saturday 2026-12-26).
- A switch is done when its "Done when" in the roadmap holds; until then the old way stays available.

## M4: own sync server and the anki-bridge connector

**Switch:** Saturday morning 2026-12-12 (moved up from 2026-12-19 on 2026-12-08, when infra C1 was done early), with a desktop backup made first (bridge plan, phase 4).

**Go / no-go:** Thursday 2026-12-10 evening. Go only when M3's "Done when" holds and the nightly dump on the server runs (infra C1: `journalctl -u anki-dump.service` shows the timer's runs since 2026-12-09 finished, and no failure alert came). Otherwise the next try is Saturday 2026-12-19 (go / no-go 2026-12-17), then 2027-01-02 (2026-12-26 is a checkpoint day), and the later targets move with it.

**Result (2026-12-10): go.** The timer's runs on 2026-12-09 and 2026-12-10 (03:05) finished and checked the dump (517 notes, 517 cards, 536 media files, integrity ok); no backup alert; `/health` 200 and `/mcp` without a token 401 (POST; a GET answers 405). The switch stays on Saturday 2026-12-12.

**Switch-day checklist** (moved here from the infra plan's former phase E1):

0. Desktop profiles `test` and `test2` sync with the own server as the same user: log them out of sync (Tools → Preferences → Syncing) or delete them first. After the real upload, a sync from one of them asks for a full sync, and **Upload** there would replace the real collection.
1. Move the collection: bridge plan, phase 4 (desktop backup, Upload from the desktop, Download on AnkiDroid, check note count, media and a review from the phone).
   - Right after it, dump on the server at once instead of waiting for the night: `sudo systemctl start anki-dump.service`; the log line `anki: opens in anki, N notes` must match the desktop's note count.
2. claude.ai → Settings → Connectors: add the anki-bridge custom connector (`/mcp` on the MCP host; the host is in the infra plan, "Values for this deployment") and log in with GitHub.
3. Remove the local stdio Anki MCP server from Claude desktop.
4. Skill: as in the table below; after pasting, check that claude.ai shows the draft's version line.
5. Scheduled-task test, connector half ([claude.md](claude.md), "Still open").
6. From the phone, computer off: "słowa dnia z Anki" and "podsumowanie z Anki" work.

**Result (2026-12-12): switched.** Server checks green before the start (dump and backup check of the night, no alerts, `/health` 200, `/mcp` 401). Desktop uploaded 567 notes, AnkiDroid downloaded them; the dump right after it read 567 notes, 567 cards, integrity ok. Note count, suspended cards, media and a phone review on the desktop checked; no full-sync prompt. Connector added, local stdio Anki MCP removed, M4 skill pasted (version line shown), scheduled-task test with the connector passed, "słowa dnia" and "podsumowanie" work from the phone with the computer off. The server still runs the read-only bridge (`6158aba`) until phase 6 is deployed.

| | Before | After |
|-|--------|-------|
| Anki sync | desktop and AnkiDroid with AnkiWeb | both with the own sync server; the daily habit is the same |
| "słowa dnia" / "podsumowanie z Anki" | only with desktop Anki open | from any device, computer off: the M4 skill, pasted into claude.ai on the switch day (now [`claude/skills/slowa-dnia-anki/SKILL.md`](../../claude/skills/slowa-dnia-anki/SKILL.md)) |
| Cards, until M5 | local MCP or import file | the connector is read-only until M5 and the local MCP is gone, so every card source uses a file on the desktop: "Karty z rozmowy" — add "make the import file" when pasting it (with a read-only connector attached Claude may otherwise try to add); words and Saturday test words — "Plik do Anki"; Monday phrases — ask for an import file in the same format (the prompt has no file fallback); gotowiec — file 3. Tag `aktywne` is skipped until M5 |
| Tracker, prompts, day plan | | unchanged (the tracker's prompts still name the old tools; the skill covers "słowa dnia" and "podsumowanie") |

**Go back when:** a full-sync prompt appears that you cannot explain, reviews or media are missing, or sync fails for more than a day.

**How:**

1. In desktop Anki and AnkiDroid, point sync back to AnkiWeb.
2. Desktop: choose **Upload** on the full-sync prompt (the desktop holds the current collection; restore the backup from the switch day first only if the desktop collection itself is damaged). AnkiDroid: **Download**.
3. Claude desktop: add the local stdio Anki MCP server back, and paste the previous skill text (the version of `claude/skills/slowa-dnia-anki/SKILL.md` before the switch, from git) into claude.ai.

**Fallback window:** the AnkiWeb account is kept until **M7** (target 2027-01-17). It is not synced in the meantime: never sync any device with AnkiWeb while the own server is in use, or the collection splits in two.

## M5 (short): cards straight to Anki

"Karty z rozmowy", the word packs, the Monday cards (week's phrases, gotowiec) and the Saturday test words go through `add_cards` (both note types, duplicates skipped, ElevenLabs audio added); no import files, no local ElevenLabs script. **Go back:** use the import file again; nothing to restore.

**Result (2026-12-13): switched.** Bridge phase 6 deployed after the first nightly backup of the real collection was green. From the phone: 7 cards (3 sentences, 4 cloze) added with ElevenLabs audio in one call, a known phrase skipped, audio plays on the phone and on desktop. Cards go through `add_cards` from Monday 2026-12-14; the per-call recording limit (10) is checked with the first larger batch. Do not ask for new recordings of specific existing notes: that replaces the whole audio field, old recordings included (bridge follow-up F5). **Status (2026-12-14):** the limit was checked (one call on 13 notes recorded 10, 3 remaining), and since the bridge review fixes deployed the same day a new recording replaces only an earlier ElevenLabs one, so asking for one is safe again.

The tracker's card prompts were switched to `add_cards` ahead of M6, on 2026-12-13: words (daily pack and Saturday test), the Monday phrases, "Karty z rozmowy" and gotowiec file 3 now call `add_cards` with ElevenLabs audio and finish leftover recordings with `record_audio` without note ids; no import file, no `sync`. The tag `aktywne` is back (`add_tags`). Left for the M6 republish: "słowa dnia" and "podsumowanie" prompts (`ANKI_HOW`, still naming the local MCP; the skill covers both), the UI notes and the Zasady tab.

## M6: scheduled tasks

**Switch:** Sunday 2027-01-03 (set up the tasks; moved up from 2027-01-03 to 2026-12-20 on 2026-12-13, moved back to 2027-01-03 on 2026-12-18 by the owner: after the holidays, so the morning task starts with the first workday); first morning run Monday 2027-01-04, first summary Friday 2027-01-08. Times: [claude.md](claude.md).

**Go / no-go:** Thursday 2026-12-31. Go only when M4 and M5 are done (roadmap "Done when") and the tracker republish (checklist step 3) is ready as a draft in `claude/drafts/`, rebuilt on the live version of that day. Otherwise the next try is Sunday 2027-01-10 (go / no-go Thursday 2027-01-07); a switch after about 2027-01-17 delays M8 (entry rule: M6 has run for 3 weeks).

**Status (2026-12-14): draft ready.** Tracker republish made from live version `1797164150-a55e` ([`claude/drafts/tracker-m6.html`](../../claude/drafts/tracker-m6.html), changes and test list in [`tracker-m6.md`](../../claude/drafts/tracker-m6.md); if the live version changes before Sunday, re-run [`tracker-m6-patch.py`](../../claude/drafts/tracker-m6-patch.py) on it), and both task prompts ([`scheduled-tasks-m6.md`](../../claude/drafts/scheduled-tasks-m6.md)). Nothing published or created yet. Decided on 2026-12-14: the whole drill in voice mode (Polish sentence said once, slowly); Friday alternatives go to `Angielski::Z rozmów` with tags `zamiennik t<N>`; the Zasady section on ElevenLabs is a short text without the local script.

**Go / no-go (2026-12-17): go**, then **moved on 2026-12-18** to Sunday 2027-01-03 (owner's choice, see "Switch"). The live tracker changed on 2026-12-18, so the draft no longer matches its base `1797164150-a55e`: it is rebuilt once, on the go / no-go day (2026-12-31), by running the patch script on the live version of that day and fixing by hand any change that no longer applies. Tracker edits until then are fine; they are picked up by that rebuild.

**Switch-day checklist** (moved here from the infra plan's former phase E2, about 30 minutes):

1. Both halves of the scheduled-task test have passed ([claude.md](claude.md), "Still open"). If not, stop and decide where M6 writes.
2. In claude.ai, create the two scheduled tasks with the times and reads/writes in [claude.md](claude.md), "Scheduled tasks (M6)"; each task prompt names the skill and its part.
3. Republish the tracker once with thin Anki prompts ([claude.md](claude.md), "Prompts from the tracker").
4. Monday: the proposals are in the tracker by 5:45; Friday: the summary is there after 20:00 (roadmap M6, "Done when").

| | Before | After |
|-|--------|-------|
| Morning | type "słowa dnia z Anki", wait for the proposals | at 5:45 the proposals are already under "5 do użycia"; picking stays manual |
| Friday | type "podsumowanie z Anki" | the summary is in the tracker after 20:00 |
| Typing by hand | | still works (same skill), e.g. to refresh |

**Go back when:** a task misses two mornings in a row, writes proposals for the wrong date, or changes a day's `use`.

**How:** pause or delete the scheduled tasks in claude.ai and type the requests by hand, as after M4. Nothing to restore: the tasks write only `anki` and `ankiStats`, which are overwritten every day or week. If a day's `use` was changed, pick again by hand.

## M10: the app replaces the tracker

**Parallel run:** 4 weeks, starting on the Sunday after M9 is done. The tracker stays the primary tool: every day goes into both; Claude and the scheduled tasks keep writing to the tracker. Whatever the app misses in daily use is fixed before the switch; if the 4 weeks show a gap, the parallel run is extended, not cut short.

**Switch (Sunday):**

1. "Pobierz kopię" in the tracker (final backup) and import it into the app.
2. Scheduled tasks and the skill move to the app's MCP ([claude.md](claude.md), "After M10").
3. The tracker becomes read-only: kept, not edited. Its "Zasady" tab and the skill point to the app.

| | Before | After |
|-|--------|-------|
| Day plan, log, mistakes, "5 do użycia" | tracker | app, on the phone and the desktop |
| Claude writes plan/log data to | the artifact database | the app's MCP |
| Cards | anki-bridge | unchanged |

**Go back when:** after the switch the app is unavailable for more than a day, or data is lost.

**How:** move the scheduled tasks and the skill back to the tracker and continue there. The tracker has not changed since the final backup, so nothing to restore in it; days entered only in the app are copied over by hand. (An export from the app in the tracker's backup format would make this lossless, because "Wczytaj kopię" adds only missing days; whether the app gets one is an M8 question.)
