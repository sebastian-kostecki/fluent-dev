# Tracker today: "Codzienny angielski"

**What it is:** the working prototype of the app. A claude.ai artifact, one HTML page (~400 KB) used every day on the desktop and the phone.
**Link:** https://claude.ai/artifact/X8odFcJqhxze6akXgFZobP (private to the owner's account). The tracker's id may appear in this private repo only, never in `bridge` or `infra` (decided 2026-12-07).
**Future:** replaced by the app at M10 (see `roadmap.md`). Until then it stays in use and nothing in the routine changes before the related milestone is done.

Snapshot as of 2026-12-07. The app spec (`app/README.md`) lists its modules; this file describes how it works and how each part moves to the app.

## How it is built

- **Plan content is code.** The 12 weeks (`WEEKS`: theme, goal, gotowiec topic, phrases, glue phrases, scene, listening and reading source, grammar), the word packs (`VOCAB`, 50 words a week in 5 packs), checkpoint questions and every prompt are JavaScript constants. Changing the plan means republishing the artifact.
- **Plan versions by date.** v2 from 2026-11-10, v3 from 2026-11-23 (gotowiec every day, linking words of the week), v4 from 2026-11-30 (quiet morning block and spoken block; from 2026-12-03 also active words), v5 from 2026-12-07 (replacement card). Older days are shown and counted by the rules of their version. "Version" is not "etap" (a stage of the program): see [glossary.md](glossary.md).
- **Tabs:** Dziś, Tydzień, Plan, Słowa, Postępy, Więcej (mistakes, gotowiec, checkpoints, books, free-time ideas, rules, backup).
- **Runtime capabilities:** `db` (the artifact database), `user` (the owner's id), `downloads` (backup and Anki import files). Without `db` it falls back to `localStorage` and shows "Zapisywane tylko w tej przeglądarce".

## Data: one collection, `data/users/<user id>`

| Document | Written by | Shape (main fields) |
|----------|------------|---------------------|
| `d<YYYY-MM-DD>` (one per day) | page | `date`, `pd` (plan day), `tasks` {task key: bool}, `min` (minimum day), `rest` (rest day), `rating`, `note`, `mins`, `extra`, `plus`, `status` (`pelny` / `czesciowy` / `minimum` / `wolny`), `use` ("5 do użycia" chosen for the day), `used` (of those, used in the conversation), `over` [{`w`: overused word, `t`: [alternatives]}], `sw` (number of alternatives from the replacement card used today, from the conversation's `Score` line), `catchupOn` (missed conversation made up on that date), `check` (checkpoint: pauses, words per minute, self-ratings) |
| `errors` | page | `items` [{`id`, `wrong`, `right`, `pl`, `at`, `lvl`, `due`, `hits` ("came back" counter), `last`, `done`}], `focus` {week: {`t`, `at`}} (focus mistake of the week). Drill intervals 1 → 2 → 5 → 10 → 14 days; "mastered" suggested after 14 days without coming back |
| `vocab` | page | `s` {word id: {`s`: `umiem` / `jeszcze`, `at`, `n`}}; `n` = once marked "not yet", so it goes to Anki |
| `gotowce` | page | {week: {`s` (steps done), `p4`, `p7` (pause counts Thu/Fri), `links` (linking words), `ban` (banned overused words), `swap` (replacement card), `act`}} |
| `books` | page | `status` {book id: status}, `custom` [{`id`, `t`, `lvl`}] |
| `anki` | **Claude** | `date`, `items` [{`en`, `pl`, `why`}] (today's phrase proposals). `why` is `pomyłka w ostatnim tygodniu` / `świeża karta` until M4, then `failed` / `fresh` / `passive` as anki-bridge returns it (`passive`: a mature card without the `aktywne` tag, known but not yet used); from M4 items also carry `id` (Anki note id), and the document carries `today` {`review`, `new`, `overdue`} (today's Anki queue) and `lastReview` (newest synced review, for a sync warning). The page shows only `en` and `pl` until the M6 republish |
| `ankiStats` | **Claude** | `date`, `from`, `to`, `stats` [{`l`, `v`, `h`}] (6 tiles; 7 from the M4 skill once anki-bridge returns `mature` at M5, 6 before that; the M4 skill adds mature notes and puts minutes and young/mature retention into the hints; the page shows any number), `use` (chosen phrases still failed in Anki), `hard` [{`en`, `pl`, `wrong`, `n`}], `tips` |

Rules Claude follows when writing: `db_get` first, then set with `ifVersion`; never change a day's `use` (the owner picks from the proposals).

## How Claude and Anki are used today

Everything goes through prompts the page generates; the owner copies them into a Claude chat.

| Moment | What happens | Anki access |
|--------|--------------|-------------|
| Morning, "słowa dnia z Anki" | Claude (skill `slowa-dnia-anki` or the prompt from the page) picks 8 phrases (hard: failed in the last 7 days; fresh: interval < 21 days; at least 5 multi-word; skips `use` of today and the last 3 days; no cloze cards; the key phrase of a sentence card, not the whole sentence) and writes the `anki` document. `Try` alternatives are not Claude's job: the page offers them itself. Under "5 do użycia" the page offers three sources to click: these proposals, the alternatives from yesterday's and today's `Try` lines ("Zamienniki do 5 do użycia") and yesterday's picks that were not used ("Wczoraj nieużyte"). A click adds the phrase to the day's `use` (at most 8) | Local Anki MCP; **desktop Anki must be open** |
| Conversation | Prompts for the AI conversation, sparring, diary, gotowiec check and preparation; content depends on the week, the day and the plan version. Since v5 the conversation opens with 5 warm-up questions for today's `use`, stops at most 4 times (focus mistake and words from the replacement card), and after "stop" gives the mistakes, `Overused / Try` lines, 3 `Mine / Better` sentences and a `Score` line | none |
| Oral drill | Prompt in the "Moje błędy" block, available every day; a task (optional) on Tuesday, Thursday and checkpoint days. Part 1: Polish sentences built from the focus mistake, the linking words and open mistakes (on checkpoint days also mastered ones). Part 2, since 2026-12-05: questions that tempt an overused word, answered with an alternative; words from the replacement card, `over` of the last 7 days and banned words, at most 6 | none |
| After the conversation | Prompt "Karty z rozmowy" (v5): always the 3 `Better` sentences plus up to 2 important mistakes, at most 5 cards, deck `Angielski::Z rozmów`, duplicates checked first. A mistake in one small word (preposition, a / the, `-s`) becomes a cloze card, note type `Luka + Audio` (`Tekst` with `{{c1::…}}`, `Podpowiedz`, `Audio`, `Nagranie`). Phrases from "5 do użycia" used in the conversation get the Anki tag `aktywne`. The owner pastes the `Overused / Try` lines (`over`), marks the used phrases (`used`) and enters the `Score` count (`sw`) | Local Anki MCP; a `.txt` file only when Claude has no Anki access |
| Words | Weekly packs; since 2026-12-03 a prompt adds the words marked "not yet" through the MCP with a duplicate check, as sentences. "Plik do Anki" (tab-separated file, note type `Basic + Audio`, deck `Angielski::Słowa`) stays as the fallback | Local Anki MCP, file as fallback |
| Monday and Saturday cards | Monday: 6 cards from the week's phrases (function phrases and the pattern of the week) and 10 cards from the gotowiec, added by the gotowiec prompt (tags `gotowiec lacznik` / `gotowiec fraza`). Saturday: words that failed in the week's word test | Local Anki MCP |
| Audio | The `Nagranie` field stays empty when a card is added; the local script `elevenlabs_anki.py` records it later (also for cloze cards) | Local Anki MCP (AnkiConnect) |
| Friday, "podsumowanie z Anki" | Claude reads review stats and hard cards from Anki and the week's day documents from the tracker, then writes `ankiStats` | Local Anki MCP |
| Backup | "Pobierz kopię" saves `angielski-kopia-<date>.json` (`app: codzienny-angielski`, `version: 2`: `logs`, `shelf`, `errors`, `vocab`, `gotowce`; **without** `anki` and `ankiStats`). "Wczytaj kopię" adds only the days that are missing | n/a |

## Limits that motivate the app

- Data reachable only through the claude.ai artifact database: no API for other clients, no own backups beyond the manual JSON.
- Plan content lives in code: every change of the plan is a republish of a ~400 KB file.
- Anki work needs the desktop with Anki open (fixed by anki-bridge at M4–M6).
- Conversation results reach the tracker by copy and paste.

## Path to the app

| Tracker today | Milestone | Target |
|---------------|-----------|--------|
| Claude reads Anki through the local MCP, desktop open | M4 | anki-bridge connector in claude.ai, from any device |
| Card files and imports (`downloads`, "Plik do Anki") | M5 | `add_cards` in anki-bridge (duplicate check, ElevenLabs audio) |
| "słowa dnia" / "podsumowanie" typed by hand | M6 | Scheduled tasks write `anki` (weekdays) and `ankiStats` (Friday) into the **tracker**, through anki-bridge |
| JSON backup | M9 | Import into the app's tables (`logs`, `errors`, `vocab`, `gotowce`, `books`) |
| Day documents, `errors`, `use` / `anki` | M9 | App MVP: Today, daily log, mistakes, "5 do użycia" with proposals from anki-bridge |
| `over`, `sw`, `gotowce.swap`, other modules (words, gotowiec, checkpoints, books, progress) | after M9 | App modules, scope decided in M8 |
| `WEEKS`, `VOCAB`, prompts as code | M8 decides | Data editable in the app, or code in the app repo (open question) |
| Claude writes through artifact database tools | M10 | Claude writes through the app's MCP; the app stores Anki note ids linked to mistakes |
| The artifact itself | M10 | Final backup, then read-only; the "Zasady" tab and the skill `slowa-dnia-anki` point to the app |
