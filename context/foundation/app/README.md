# App spec (draft)

**Status:** draft, collects requirements; scope is agreed in roadmap milestone M8.

The current tracker ("Codzienny angielski", a Claude artifact) is the working prototype. Every block below exists there today and is used daily.

## Stack (proposal)

Laravel + Inertia + Vue + PostgreSQL, deployed like the other kostecki.dev apps. An MCP server for Claude (e.g. Laravel's official MCP package), with the same OAuth model as anki-bridge.

## Modules in the prototype

| Module | What it does today |
|--------|--------------------|
| Today | Day of the 12-week plan; weekday blocks: quiet morning (Anki, word pack, "5 do użycia", short video, quiet gotowiec step or book) and spoken block (third-person minute, gotowiec aloud, AI conversation, cards); light Saturday, free Sunday; minimum day; rest day; catch-up conversations |
| Plan | 12 weeks with theme, goal, gotowiec topic, phrases, glue phrases, listening and reading sources, grammar point; plan versions by date |
| Prompts | Day-specific prompts: conversation, phrases before the conversation, cards from the conversation, sparring, drill, gotowiec check, diary |
| Words | 50 words a week in 5 packs; self-test; "to learn" words exported to Anki |
| 5 do użycia | Five words/phrases to use in today's conversation; proposals from Anki (anki-bridge) and from replacements of overused words |
| Overused words | "Overused: … / Try: …" lines after each conversation; weekly ranking. From 2026-12-07 a **weekly replacement card** (made on Friday) replaces banned words |
| Mistakes | Focus mistake of the week; open/mastered list with "came back" counter; oral drill (also practising alternatives for overused words) |
| Gotowiec | Weekly 2-minute speech: write, check (3 files), record, steps through the week, pause counts Thu/Fri, linking words of the week |
| Checkpoints | Every 4 weeks: two recordings, pauses, words per minute, self-ratings |
| Books, free time | Graded-reader shelf with statuses; material lists by level |
| Progress | Streak, activity heatmap, minutes per week, conversations per week, checkpoint table, weekly Anki summary |
| Rules | The plan's rules and change log |

## Data in the prototype (to migrate)

The tracker can export a JSON backup ("Pobierz kopię"). Current documents: daily logs (`d<date>`: tasks, minutes, status, rating, note, `use`, `over`, checkpoint), `errors`, `vocab`, `gotowce` (per week: steps, pauses, links, replacements), `books`, `anki` (today's phrases), `ankiStats` (weekly summary). Migration = import of that JSON into the app's tables. Full data shapes and the part-by-part path to the app: [`../tracker.md`](../tracker.md).

## Open questions for M8

- MVP scope: which modules first? (Proposal: Today, daily log, mistakes, "5 do użycia", import.)
- Tech stack: is the proposal above (Laravel + Inertia + Vue + PostgreSQL, Laravel's MCP package) confirmed, or does something else fit better? To weigh: same stack and deploy as the other kostecki.dev apps, the maturity of the MCP package and its OAuth support, and the answers to the phone (PWA, offline) and plan-contents questions below.
- Do plan contents (weeks, prompts, word packs) become data (editable in the app) or stay in code?
- Etap 2 (from about 2027-01-25) changes the routine, and etap 3 will again. The data model holds etap and plan version as data with dates (each day is counted by the rules valid on its date), so a new etap is new data, not a new schema. Which parts of etap 2 does the MVP cover?
- Reuse across etaps: which modules are permanent (proposal: daily log, mistakes, "5 do użycia", overused words, progress) and which depend on the etap (gotowiec, word packs, checkpoints on fixed plan days, the 12-week structure)? Etap 3 ("English at work") may need different modules, not only different content. Proposed check before M8 closes: etap 2 can be written into the data model without a schema migration, and etap 3 at least as a sketch. This depends on the question above about plan contents as data or code.
- Phone use: responsive web is enough, or a PWA with offline support?
- Visibility of the app repo: private, or public with the personal plan content moved to data?
- Known but unused phrases (direction decided 2026-12-07, details for M8): Anki is for recall, the app for active use. The app keeps the history of used phrases by Anki note id (proposals carry `id` from M4) and adds 1–2 phrases that Anki knows well (interval ≥ 21 days) but that were never used in a conversation to the "5 do użycia" proposals. anki-bridge gets no new rule for this: the app reads candidate notes through `search_notes` and filters by its own history. Open: how many slots, and whether it needs paging beyond `search_notes`' limit of 100. When this lands, anki-bridge's own passive group is turned off (`PASSIVE_N=0`): once `aktywne` is dropped, that group would propose every mature phrase.
- The Anki tag `aktywne` copies the app's "used" state into Anki. Once the app holds that history by note id, drop the tag: stop adding it, and take the "active words in Anki" tile from the app.
