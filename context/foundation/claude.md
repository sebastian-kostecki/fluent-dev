# Claude inventory

What Claude does in this project: skills, scheduled tasks, connectors and the prompts the tracker generates, and what each one reads and writes. Snapshot as of 2026-12-07, with the target state after M6 and M10.

Claude keeps no state (architecture boundary rule 4): skills hold rules, everything that must last goes to the tracker (later the app) or to Anki. Skills and scheduled tasks live in the owner's claude.ai account, not in a repo. The skill's text is versioned in this repo: [`claude/skills/slowa-dnia-anki/SKILL.md`](../../claude/skills/slowa-dnia-anki/SKILL.md). Change it there first, then paste it into claude.ai, where it runs. It contains the tracker id and the owner's user id, which may appear in this private repo only, never in `bridge` or `infra`.

Other connectors on the account (mail, drive and so on) are not part of this project and are not listed.

## Today

### Skills

| Skill | Trigger | Reads | Writes |
|-------|---------|-------|--------|
| `slowa-dnia-anki`, part "słowa dnia" | "słowa dnia z Anki" (by hand, in the morning) | Anki through the local MCP: phrase cards in `Angielski` failed in the last 7 days or with interval < 21 days; tracker: `use` of today and the last 3 days, `over` of recent days (may add 1–2 `Try` alternatives that exist as cards) | tracker `anki` (8 proposals, `db_get` then set with `ifVersion`) |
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

Changes come in at M4 (connector), M5 (write tools) and M6 (scheduled tasks).

### Connectors

| Name | Since | Gives Claude |
|------|-------|--------------|
| anki-bridge (custom connector in claude.ai, GitHub login) | M4 | `search_notes`, `get_notes`, `daily_phrases`, `week_stats`, `find_similar`, `sync_now`; from M5 `add_cards`, `update_note`, `suspend`/`unsuspend`, `add_tags`/`remove_tags`, `record_audio`. Works from any device, the computer can be off |
| Tracker database | unchanged | as today |

The local Anki MCP server is removed from Claude desktop at M4.

### Skills

`slowa-dnia-anki` keeps both parts and the tracker details, but takes its Anki data from anki-bridge: `daily_phrases` with `exclude` = `use` of today and the last 3 days, and `week_stats` for the summary. `Try` alternatives stay Claude's and the tracker's business: anki-bridge knows nothing about overused words.

### Scheduled tasks (M6)

Times are Europe/Warsaw.

| Task | When | Reads | Writes |
|------|------|-------|--------|
| Today's phrases | Mon–Fri 5:20 | tracker `use` of today and the last 3 days; anki-bridge `daily_phrases` | tracker `anki` (never a day's `use`) |
| Weekly summary | Fri 20:00 | anki-bridge `week_stats`; tracker `use` and `used` of this week | tracker `ankiStats` |
| Later, not in M6: duplicate scan and cards with 3+ lapses | Sunday, time not set | anki-bridge `search_notes`, `find_similar` | proposals only; where they are stored is not decided |

### Prompts from the tracker

- "Karty z rozmowy", words, Monday and Saturday cards: `add_cards` through anki-bridge (both note types, duplicates skipped, ElevenLabs audio added); no import files.
- The local ElevenLabs script is replaced by `record_audio`; the tracker's "Zasady" tab drops imports and the script.
- Other prompts unchanged.

### To settle (M2–M6)

Skills and the tracker's prompts get a full audit on a clean context (change `skills-audit` here) before the M2 plan, because some findings change bridge contracts. Known leads:

- The rules for picking 8 phrases exist twice: in the skill and in the tracker's "słowa dnia" prompt.
- The skill's phrase tags lack `slowo` and `zwroty`, which the bridge plan's `PHRASE_TAGS` has.
- Cloze cards (`Luka + Audio`) can carry phrase tags but have no bold answer to read `en` from; the bridge plan now reads them from the audio-text and hint fields.
- The skill may add `Try` alternatives to the proposals, while the tracker already offers them itself.

- `week_stats` returns no share of Easy ratings and no count of `tag:aktywne` notes, both used by the summary's tiles today. Either the skill gets them another way (e.g. `search_notes`), or `week_stats` grows; the latter is a bridge change.
- Check that a scheduled task can use both the anki-bridge connector and the tracker database without anyone present. If not, M6 needs a different place to write.

## After M10

| Area | Change |
|------|--------|
| Connectors | anki-bridge (MCP) and the **app's MCP** (same OAuth model, [decision 0004](decisions/0004-machine-endpoints-outside-access.md)). The tracker database is no longer written; the tracker is read-only. |
| Skill | `slowa-dnia-anki` points to the app: proposals and the weekly summary go through the app's MCP. It no longer needs the tracker id. Whether it keeps its name or is replaced is decided at M10. |
| Scheduled tasks | Same tasks and times, written to the app instead of the tracker. The app may get proposals from anki-bridge over REST itself; then the morning task only triggers or checks it (decided with the REST contract). |
| After a conversation | Claude writes mistakes and overused words into the app; on "dodaj karty" it calls `add_cards` and the app stores the returned note ids linked to the mistakes. |
| Prompts | Generated by the app instead of the tracker (where their content lives is an M8 question). |
