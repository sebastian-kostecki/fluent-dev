# Claude inventory

What Claude does in this project: skills, scheduled tasks, connectors and the prompts the tracker generates, and what each one reads and writes. Snapshot as of 2026-12-07, with the target state after M6 and M10.

Claude keeps no state (architecture boundary rule 4): skills hold rules, everything that must last goes to the tracker (later the app) or to Anki. Skills and scheduled tasks live in the owner's claude.ai account, not in a repo. The skill's text is versioned in this repo: [`claude/skills/slowa-dnia-anki/SKILL.md`](../../claude/skills/slowa-dnia-anki/SKILL.md). Change it there first, then paste it into claude.ai, where it runs. From the M4 draft on, the line under the title gives the version date; after pasting, check that claude.ai shows the same line. It contains the tracker id and the owner's user id, which may appear in this private repo only, never in `bridge` or `infra`.

Other connectors on the account (mail, drive and so on) are not part of this project and are not listed.

## Today

### Skills

| Skill | Trigger | Reads | Writes |
|-------|---------|-------|--------|
| `slowa-dnia-anki`, part "słowa dnia" | "słowa dnia z Anki" (by hand, in the morning) | Anki through the local MCP: phrase cards (not cloze) in `Angielski` failed in the last 7 days or with interval < 21 days, `en` = the key phrase when the card has one; tracker: `use` of today and the last 3 days | tracker `anki` (8 proposals, `db_get` then set with `ifVersion`) |
| `slowa-dnia-anki`, part "podsumowanie" | "podsumowanie z Anki" (by hand, usually Friday) | Anki: review stats of this and last week, notes added this week, cards with 3+ lapses, cards failed this week, share of Easy ratings, count of `tag:aktywne`; tracker: `use` and `used` of this week's day documents | tracker `ankiStats` (6 tiles, `use`, `hard`, `tips`) |

Never writes: a day's `use` (the owner picks), `over` (the owner pastes it).

### Scheduled tasks

None. Everything above is started by hand.

### Connectors and tools

| Name | Where it runs | Gives Claude | Used by |
|------|---------------|--------------|---------|
| Local Anki MCP server (stdio, AnkiConnect) | Claude desktop on the owner's Windows PC; **Anki desktop must be open** | search notes, note details, review stats, add cards | the skill, "Karty z rozmowy", word packs |
| Tracker database (artifact `db` capability) | claude.ai | `db_get`, `db_list`, `db_write` on `data/users/<user id>` | the skill |

### Prompts from the tracker

The tracker generates prompts for each moment of the day; the owner copies them into a Claude chat. Full description: [tracker.md](tracker.md), table "How Claude and Anki are used today".

| Moment | Claude reads | Claude writes |
|--------|--------------|---------------|
| Morning, "słowa dnia" (prompt variant of the skill) | Anki, tracker `use` | tracker `anki` |
| Conversation, phrases before it, sparring, diary, gotowiec check and preparation | only the prompt; the conversation prompt carries today's `use`, the replacement card and the focus mistake | nothing; results (mistakes, `Overused / Try`, `Mine / Better`, `Score`) go back by copy and paste |
| Oral drill (prompt in "Moje błędy") | only the prompt, built from the focus mistake, linking words, open mistakes and, in part 2, the replacement card and `over` of the last 7 days | nothing |
| After the conversation, "Karty z rozmowy" | the conversation | 3–5 cards to Anki through the local MCP (`Basic + Audio`, or cloze `Luka + Audio` for a one-word mistake), tag `aktywne` on used phrases; a `.txt` file only without Anki access |
| Words, "add through MCP" | the week's word pack (words marked "not yet") | cards to Anki with a duplicate check |
| Monday: week's phrases and gotowiec; Saturday: failed test words | the week's phrases, the checked gotowiec, the test result | cards to Anki (6 + 10 on Monday) |
| Friday, "podsumowanie z Anki" | Anki, tracker day documents | tracker `ankiStats` |

## After M6

Changes come in at M4 (connector and skill), M5 (write tools) and M6 (scheduled tasks, tracker republish). Which rule lives where is fixed by [decision 0005](decisions/0005-one-home-per-rule.md); the audit behind it: `context/archive/skills-audit/audit.md`.

### Connectors

| Name | Since | Gives Claude |
|------|-------|--------------|
| anki-bridge (custom connector in claude.ai, GitHub login) | M4 | `search_notes`, `get_notes`, `daily_phrases`, `today_status`, `week_stats`, `find_similar`, `sync_now`; from M5 `add_cards`, `update_note`, `suspend`/`unsuspend`, `add_tags`/`remove_tags`, `record_audio`. Works from any device, the computer can be off |
| Tracker database | unchanged | as today |

The local Anki MCP server is removed from Claude desktop at M4.

### Skills

`slowa-dnia-anki` switches to anki-bridge **at M4**, when the local MCP goes (pasted into claude.ai on the M4 switch day, 2026-12-12; text: [`claude/skills/slowa-dnia-anki/SKILL.md`](../../claude/skills/slowa-dnia-anki/SKILL.md)). It keeps both parts and the tracker details and holds only tracker rules; selection and reading of cards are anki-bridge's:

- "słowa dnia": `today_status` first (today's queue; `last_review` older than 36 hours means a device has probably not synced: the skill warns and goes on), then `daily_phrases` with `exclude` = `use` of today and the last 3 days; writes `anki` with the note `id` and `why` as returned (`failed` / `fresh` / `passive`), plus today's queue and `lastReview`.
- "podsumowanie": `week_stats` for this week (Monday to today) and the previous week, `today_status` for `new_waiting`, `search_notes` `total` for the `tag:aktywne` count; tiles (7 instead of 6: minutes, young/mature retention and the mature count are new; the mature tile and the deck tip only from M5, when anki-bridge returns `mature`, `by_deck` and `by_note_type`), tips and the tracker's `use` / `used` stay in the skill.
- Runs without a person: on a tool error it writes nothing and ends with one line naming the error; dates are Europe/Warsaw.
- No `Try` alternatives: the tracker offers them itself ("Zamienniki do 5 do użycia"); anki-bridge knows nothing about overused words.

### Scheduled tasks (M6)

Times are Europe/Warsaw.

| Task | When | Reads | Writes |
|------|------|-------|--------|
| Today's phrases | Mon–Fri 5:20 | tracker `use` of today and the last 3 days; anki-bridge `today_status`, `daily_phrases` | tracker `anki` (never a day's `use`) |
| Weekly summary | Fri 20:00 | anki-bridge `week_stats`, `today_status`, `search_notes` (`total`); tracker `use` and `used` of this week | tracker `ankiStats` |

Each task prompt names the skill and its part ("use the skill `slowa-dnia-anki`, part …"), so it does not depend on the skill's trigger phrase.
| Later, not in M6: duplicate scan and cards with 3+ lapses | Sunday, time not set | anki-bridge `search_notes`, `find_similar` | proposals only; where they are stored is not decided |

### Prompts from the tracker

Between M4 and M5 the connector is read-only: card prompts fall back to import files ([transitions.md](transitions.md), M4).

At M6 the tracker is republished once ([transitions.md](transitions.md), M6 checklist) with thin Anki prompts:

The card prompts (words, the week's phrases, "Karty z rozmowy", gotowiec file 3) already went to `add_cards` on 2026-12-13, ahead of M6 ([transitions.md](transitions.md), M5); the M6 republish does the rest of this list.


- "Słowa dnia z Anki" and "Podsumowanie z Anki": only "use the skill `slowa-dnia-anki`" and the date; no copy of its rules, no tool names.
- "Karty z rozmowy", words, the week's phrases, gotowiec file 3: what to card (how many, which type, which tags) and `add_cards` with structured fields; no HTML formats, no import file, no `sync`, no "Nagranie empty, my script records it later". Duplicates and ElevenLabs audio are the tool's job.
- `ANKI_HOW` names the anki-bridge connector; "Anki desktop must be open" goes.
- "5 do użycia" shows what the skill writes into `anki` since M4: the label covers all three groups, not only "phrases that were hard lately"; `passive` items are marked as known but not yet used; one line with today's queue (`today`); a warning when `lastReview` is older than 36 hours; a warning when the `anki` document is not from today, so a missed morning run is visible.
- New Friday prompt next to the replacement card: when the card for next week is saved, its alternatives go to Anki through `add_cards`, one sentence about the owner's life per alternative, the alternative as the key phrase, the note "zamiast: <overused word>", tag `zamiennik`; duplicates skipped by the tool. Overused words themselves never become cards. Reason: the card changes every week, and without Anki an alternative stops being practised once it leaves the card (decided 2026-12-07).
- Fixes from the audit: catch-up conversations get the v4/v5 extras like the daily prompt (otherwise "Karty z rozmowy" v5 asks for Better sentences that were never given); the Zasady tab drops imports and the 5–10 cards text, shows the current "Karty z rozmowy", and says the same about ElevenLabs as the routine; the drill says how part 1 works in voice mode; the Saturday conversation asks for used phrases once (in `Score`).
- Conversation, sparring, drill and diary prompts are otherwise unchanged.

### Settled by the skills audit (2026-12-07)

[`context/archive/skills-audit/audit.md`](../archive/skills-audit/audit.md), decisions D1–D8:

- Selection rules for "słowa dnia" live only in anki-bridge from M4; the skill and the tracker no longer copy them.
- `en`/`pl` come from the key phrase of a sentence card (`<small><b>key</b> = meaning</small>`), otherwise from the first bold text and the front.
- Cloze notes are never "słowa dnia" candidates; `week_stats` reads them from their own fields.
- `week_stats` grows generically: `ratings` (Easy share), `hard` = lapses ≥ `HARD_LAPSES` with `id` and `wrong`; `search_notes` returns `total` (the `tag:aktywne` count).
- `why` = `failed` / `fresh`; `en` has no commas or semicolons (the tracker splits `use` on both).
- `add_cards` takes structured fields and owns the HTML formats and the key-phrase duplicate check (M5).
- The skill drops `Try` alternatives (done in the current skill text) and its tag list matches the bridge's `PHRASE_TAGS`.

### Added after the audit (2026-12-07)

What Anki can tell the plan beyond the audit's contract, now in the bridge plan for M2 (`bridge/context/2026-12-04-anki-bridge-plan.md`):

- `daily_phrases` gets a third group, `passive`: mature phrases (interval ≥ `MATURE_IVL`, 21 days) without the `aktywne` tag. They have places of their own (`PASSIVE_N`), so phrases the owner knows from cards but has not used yet reach "5 do użycia". `why` = `failed` / `fresh` / `passive`.
- New read-only tool `today_status`: today's queue with deck limits, overdue cards, `done`, what was studied today (reviews, new, minutes), a forecast, `new_waiting` (backlog of unstudied new cards) and `last_review` (a stale value means a device has not synced).
- `week_stats` adds minutes, young/mature retention, mature notes at the start and end of the range, and reviews and retention by deck and by note type.
- Split set on 2026-12-07 (plan audit): M2 delivers what the M4 skill needs first; `week_stats` `minutes_per_day`, `mature`, `by_deck`, `by_note_type` and `today_status` `forecast` / `studied` come in M5 (bridge phase 6). Until then the skill shows 6 tiles and skips the deck tip.

### Still open

- Whether a scheduled task can use both the anki-bridge connector and the tracker database without anyone present. Test in two halves: **by 2026-12-11** (before the M4 switch on 2026-12-12) a one-off scheduled task in claude.ai that reads and writes the tracker database (needs no anki-bridge); on the M4 switch day the same with the connector. If either half fails, M6 (and the morning flow after M10) needs a different place to write; decide that before M4. **Tracker half passed on 2026-12-09:** a one-off scheduled task read `anki` and wrote a separate test document (`schedtest`, deleted afterwards) at 08:20 Europe/Warsaw; nothing else changed. **Connector half passed on 2026-12-12** (M4 switch day): a one-off scheduled task called `today_status` through the anki-bridge connector and returned today's queue. Both halves passed, so M6 can write to the tracker from scheduled tasks.
- Whether `slowo`, `zwroty` and `kolokacja` exist on any card (no current prompt makes them): count notes per tag on the local copy of the collection during the M2 manual check.

## After M10

| Area | Change |
|------|--------|
| Connectors | anki-bridge (MCP) and the **app's MCP** (same OAuth model, [decision 0004](decisions/0004-machine-endpoints-outside-access.md)). The tracker database is no longer written; the tracker is read-only. |
| Skill | `slowa-dnia-anki` points to the app: proposals and the weekly summary go through the app's MCP. It no longer needs the tracker id. Whether it keeps its name or is replaced is decided at M10. |
| Scheduled tasks | Same tasks and times, written to the app instead of the tracker. anki-bridge's passive group is turned off (`PASSIVE_N=0`) when the app proposes known-but-unused phrases from its own history ([app/README.md](app/README.md)). The app may get proposals from anki-bridge over REST itself; then the morning task only triggers or checks it (decided with the REST contract). |
| After a conversation | Claude writes mistakes and overused words into the app; on "dodaj karty" it calls `add_cards` and the app stores the returned note ids linked to the mistakes. |
| Prompts | Generated by the app instead of the tracker (where their content lives is an M8 question). |
