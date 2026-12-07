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
| `d<YYYY-MM-DD>` (one per day) | page | `date`, `pd` (plan day), `tasks` {task key: bool}, `min` (minimum day), `rest` (rest day), `rating`, `note`, `mins`, `extra`, `plus`, `status` (`pelny` / `czesciowy` / `minimum` / `wolny`), `use` ("5 do użycia" chosen for the day), `used` (of those, used in the conversation), `over` [{`w`: overused word, `t`: [alternatives]}], `sw` (alternatives from the replacement card used today), `catchupOn` (missed conversation made up on that date), `check` (checkpoint: pauses, words per minute, self-ratings) |
| `errors` | page | `items` [{`id`, `wrong`, `right`, `pl`, `at`, `lvl`, `due`, `hits` ("came back" counter), `last`, `done`}], `focus` {week: {`t`, `at`}} (focus mistake of the week). Drill intervals 1 → 2 → 5 → 10 → 14 days; "mastered" suggested after 14 days without coming back |
| `vocab` | page | `s` {word id: {`s`: `umiem` / `jeszcze`, `at`, `n`}}; `n` = once marked "not yet", so it goes to Anki |
| `gotowce` | page | {week: {`s` (steps done), `p4`, `p7` (pause counts Thu/Fri), `links` (linking words), `ban` (banned overused words), `swap` (replacement card), `act`}} |
| `books` | page | `status` {book id: status}, `custom` [{`id`, `t`, `lvl`}] |
| `anki` | **Claude** | `date`, `items` [{`en`, `pl`, `why`: `pomyłka w ostatnim tygodniu` / `świeża karta`}] (today's phrase proposals) |
| `ankiStats` | **Claude** | `date`, `from`, `to`, `stats` [{`l`, `v`, `h`}] (6 tiles), `use` (chosen phrases still failed in Anki), `hard` [{`en`, `pl`, `wrong`, `n`}], `tips` |

Rules Claude follows when writing: `db_get` first, then set with `ifVersion`; never change a day's `use` (the owner picks from the proposals).

## How Claude and Anki are used today

Everything goes through prompts the page generates; the owner copies them into a Claude chat.

| Moment | What happens | Anki access |
|--------|--------------|-------------|
| Morning, "słowa dnia z Anki" | Claude (skill `slowa-dnia-anki` or the prompt from the page) picks 8 phrases (hard: failed in the last 7 days; fresh: interval < 21 days; at least 5 multi-word; skips `use` of the last 3 days) and writes the `anki` document. The page shows them under "5 do użycia"; a click adds a phrase to the day's `use` | Local Anki MCP; **desktop Anki must be open** |
| Conversation | Prompts for the AI conversation, sparring, drill, diary, gotowiec check and preparation; content depends on the week, the day and the plan version | none |
| After the conversation | Prompt "Karty z rozmowy": Claude adds 3–5 cards (Better sentences, mistakes, missing sentences) straight to Anki, or makes an import file. The owner pastes the "Overused: … / Try: …" lines into the page (`over`), marks the used phrases (`used`) and enters `sw` | Local Anki MCP or a `.txt` file imported on the desktop |
| Words | Weekly packs; "Plik do Anki" downloads a tab-separated import file (note type `Basic + Audio`, deck `Angielski::Słowa`), or a prompt adds the words through the MCP with a duplicate check | File import or local Anki MCP |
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
