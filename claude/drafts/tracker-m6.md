# Tracker republish for M6 (draft)

Draft of checklist step 3 in [transitions.md](../../context/foundation/transitions.md), M6: the tracker republished once with thin Anki prompts ([claude.md](../../context/foundation/claude.md), "Prompts from the tracker"). Publish on the switch day, Sunday 2027-01-03, not before. The live tracker changed on 2026-12-18: rebuild the draft with the patch script on the go / no-go day, 2026-12-31 (see "Switch day", step 1).

- **Base:** live artifact `f4091992-2dfe-44b2-bef7-e439f2c01982`, version `1797164150-a55e`, read 2026-12-14 (411 377 bytes, sha256 `a6db3401…552624c`).
- **Draft:** [`tracker-m6.html`](tracker-m6.html) (390 795 bytes, sha256 `f49e921e…2b92026`).
- **Patch:** [`tracker-m6-patch.py`](tracker-m6-patch.py) makes the draft from the base: `python3 tracker-m6-patch.py <live.html> <out.html>`. Every change is an exact replacement that must match once, so on a changed base it stops at the change that no longer fits.
- Data model, database and capabilities are unchanged: the page reads `anki` fields the skill has written since M4 (`id`, `why`, `today`, `lastReview`) and writes nothing new.

## Changes

"Bullet" names the bullet in claude.md, "Prompts from the tracker", that the change satisfies. The card prompts switched on 2026-12-13 (words, week's phrases, "Karty z rozmowy", gotowiec file 3) are touched only by C8.

| # | What | Where (function or section) | Why | Bullet |
|---|------|-----------------------------|-----|--------|
| C1a | `ANKI_HOW` names the anki-bridge connector; no tool names, no local MCP, no "Anki desktop must be open"; stops when the connector or the skill is missing | `ANKI_HOW` | the local MCP is gone since M4 | "`ANKI_HOW` names the anki-bridge connector" |
| C1b | "Słowa dnia z Anki" prompt: only "use the skill `slowa-dnia-anki`, part „Słowa dnia”", `ANKI_HOW` and the date; the selection rules, queries and document shape are gone | `ankiDayPrompt` | the skill and anki-bridge own the rules (decision 0005) | "Słowa dnia z Anki and Podsumowanie z Anki" |
| C1c | "Podsumowanie z Anki" prompt: the same, part „Podsumowanie z Anki” | `ankiStatsPrompt` | as C1b | as C1b |
| C2a–b | Notes of both prompts in "Anki na dziś": proposals come by themselves Mon–Fri before 5:45, the summary on Friday after 20:00; the prompts are for a refresh ("ręcznie, tylko do odświeżenia") | `ankiDayItems` (`ap-dzien`, `ap-stats`) | scheduled tasks from 2027-01-04 | task brief: UI notes |
| C2c | "Anki na dziś" intro: any device, connector, cards with ElevenLabs audio, no files; proposals and summary come by themselves | `ankiDayBlock` | the old text said "na komputerze, przy otwartym Anki" | "Anki desktop must be open goes" |
| C2d | Empty summary block: arrives Friday after 20:00, type "podsumowanie z Anki" to refresh | `ankiStatsBlock` | as C2c | as C2c |
| C2e | Gotowiec card note: connector instead of "na komputerze, przy otwartym Anki" (UI note only, prompt unchanged) | `gotowiecBlock` | as C2c | as C2c |
| C3 | "5 do użycia" proposals: label covers all three groups; `passive` items marked "znasz, jeszcze nieużyta"; one line with today's queue ("Dziś w Anki: R do powtórki (w tym Z zaległych), N nowych", from `today`); warning when `lastReview` is null or older than 36 hours (today only); warning when the `anki` document is not from today (today, Mon–Fri, from 5:45 on); before 5:45, on other days and on weekends a neutral line; "Anki nie ma dziś propozycji" for an empty list from today | `ankiPart` (+ const `ANKI_STALE_H`) | M6 "Done when": "5 do użycia" warns when the proposals are not from today | "5 do użycia shows what the skill writes" |
| C4a | Friday prompt "Zamienniki z karty do Anki" under the saved card for next week (Fri and Sat, only once the card is saved and has alternatives) | `overBlock`, `#swapnext` | alternatives stop being practised once they leave the card (decided 2026-12-07) | "New Friday prompt next to the replacement card" |
| C4b | New prompt: `add_cards` (via `ANKI_ADD` and `ANKI_AUDIO`, as the other card prompts), one sentence about the owner's life per alternative, the alternative as the key phrase, note "zamiast: <word>", deck `Angielski::Z rozmów`, tags `zamiennik t<next week>`; never a card for the overused word; duplicates skipped by the tool | new `swapAnkiPrompt` | deck and week tag chosen by the owner on 2026-12-14 | as C4a |
| C4c | Friday task "Karta zamienników na następny tydzień" says the prompt under the card adds the alternatives | `swapTask` in `dayPlanV4` | the new step belongs to the same 5 minutes | as C4a |
| C5a | Catch-up conversation and sparring get the v4/v5 extras like the daily prompt (`v4x(p, null)`, without the morning video and without that day's `use`) | `catchupBlock` | audit F04: "Karty z rozmowy" v5 asked for Better sentences a catch-up never gave | "Fixes from the audit": catch-up |
| C5b | Drill part 1 in voice mode: the Polish sentence is said once, slowly, then Claude waits | `drillPrompt` | audit F18; the owner chose voice for the whole drill on 2026-12-14 | "Fixes from the audit": drill |
| C5c | With v5 the conversation no longer asks "which of them I used" at the end; the `Score` line carries it (affects Saturday, where the warm-up is off) | `aiPrompt`, `usePart` | audit F20 | "Fixes from the audit": Saturday |
| C6 | "Karty z własnej listy słówek" prompt: `add_cards` sentence cards in `Angielski::Słowa`, tags `slowa lista <topic>`, instead of a `.txt` import file | `ankiListPrompt` | the Zasady tab still offered an import through it | "the Zasady tab drops imports" |
| C7a | Zasady, "Zmiany w planie": new entry "Od 4 stycznia" (proposals and summary by themselves, refresh by hand, Friday alternatives, cards straight to Anki, drill in voice) | `renderRules`, `zmiany` | the owner reads changes there | Zasady |
| C7b–j | Zasady, "Słowa" and "Anki: co wpisywać": no import, no "Plik do Anki", 3–5 cards instead of 5–10, sources include the Monday cards and the Friday alternatives, audio from ElevenLabs, current "Karty z rozmowy" text (connector, no file) and its v5 prompt (`ankiPrompt([], true)` instead of the pre-v5 `ankiPrompt()`), tags `zamiennik` and `luka`, own word list through the connector | `renderRules`, `slowa`, `anki` | audit F15 | Zasady: "drops imports and the 5–10 cards text, shows the current Karty z rozmowy" |
| C7k–l | Zasady, "Nagrania ElevenLabs w Anki": short text: cards get ElevenLabs audio when Claude adds them, 10 per call and the rest at once, a new recording of a specific card replaces only an earlier ElevenLabs one (`el_`), gotowiec still by `nagranie_gotowca.py`. The setup, the routine and the code of the local `elevenlabs_anki.py` are gone, and so is `EL_SCRIPT` | `renderRules`, `nagrania`; const `EL_SCRIPT` | the owner chose a short text without the script on 2026-12-14; the script is in the artifact's version history | Zasady: "says the same about ElevenLabs as the routine" |
| C7m–r | Zasady, "Gotowiec": only `nagranie_gotowca.py` reviews recordings; file 3 goes to Anki through the connector; the API key comes from the Windows variables (the setup lived in the removed section) | `renderRules`, `gotowiec` | as C7k | as C7k |
| C7s–u | Zasady, "Po rozmowie": cards with ElevenLabs audio instead of "synchronizuje Anki"; no import file when the computer is off; drill part 1 said aloud | `renderRules`, `bledy` | as C7b, C5b | Zasady |
| C8a–c | Card prompts that finish leftover recordings (words and week's phrases, "Karty z rozmowy", gotowiec file 3): stop when a call records nothing and report which failed and why | `ANKI_AUDIO` and the two literal copies of that sentence, the gotowiec prompt | `record_audio` since bridge `m5-review-fixes` (deployed 2026-12-14): a note that keeps failing can leave `remaining` above 0 | task brief: card prompts |

### Left as they are, on purpose

- Collapsed "Starsze zmiany" in Zasady (3 Dec, 30 Nov, 23 Nov, 10 Nov) still mention imports and `elevenlabs_anki.py`: dated history, not rules.
- Task texts of plan versions v1–v3 ("Karty z rozmowy: 5–10 zdań… import", "Import do Anki"): they render only days before 2026-11-30.
- The "Plik do Anki" buttons in the Słowa tab and the `downloads` capability (also used by "Pobierz kopię"): no capability change in this republish; Zasady no longer points to the buttons.
- Zasady, "Typ notatki Basic + Audio (jednorazowo)": a one-time setup already done; the part of F15 about it is not in the M6 list.
- `ap-rozmowa` note for weeks before v5 ("Bez dostępu… dostaniesz plik jak dawniej"): shown only for weeks 1–5.

### Known, not fixed here

- After a catch-up conversation the banner says to use "Karty z rozmowy" from under today's prompt. That prompt writes today's day document (`over` replaced, `used`, `sw`), so a catch-up done after today's conversation overwrites today's `over` with the catch-up's lines. Before C5a the catch-up gave no `Overused` lines, so the risk is new in practice. Until a fix: do the catch-up before today's conversation, or paste the "Karty z rozmowy" prompt from Zasady (no tracker part).
- On a Monday after a Sunday without reviews, `lastReview` is usually more than 36 hours old at 5:20, so the sync warning shows. That is the skill's own 36-hour rule; the text is conditional ("Jeśli od tego czasu powtarzałeś na telefonie…").

## Checks done on 2026-12-14

- The draft parses; its one script passes `node --check`.
- `diff` against the base shows 47 hunks, each one a change above; nothing else differs. C7k, C7l and C8 were added later that day: the patch was run again on the same base and the script passes `node --check`.
- The page script runs in node with stubbed `document` and `localStorage`; the changed functions were called with test data: `ankiPart` with no document, a document from 3 days ago (warning today, neutral line for a past day), today's document with `lastReview` 40 hours old (warning), fresh, `null` (warning "brak"), a pre-M4 document without `lastReview` and `today` (no warning, no queue line) and an empty list; `swapAnkiPrompt` (a word without alternatives is left out), `ankiListPrompt`, `drillPrompt`, Saturday `aiPrompt` with v5 (one used-list, in `Score`), `catchupBlock` (v5 extras present), `renderRules`.

## Switch day, Sunday 2027-01-03

1. Save the live `index.html` (`read_file` with `paths`) and keep it until the switch has held a week: it is the rollback file. `get_artifact` on the tracker. If the version is still `1797164150-a55e`, publish `tracker-m6.html` with `publish_version` (or `publish_files`), `base_version` = that id. If it changed: run the patch on the saved live file, run the checks below, then publish the result with the new id as `base_version`. A change that fails to apply: re-do it by hand from the table above.
2. Checks on a re-applied draft: `node --check` on the extracted script; `diff` against the new live version shows only the changes in the table.
3. Publish before creating the scheduled tasks (checklist step 2 or 3 order does not matter, but both on Sunday).

### Manual test

Sunday shows no "5 do użycia" and no "Anki na dziś" (free day), so part of the test is in the Plan preview and the rest on the first weekdays.

Sunday, after publishing, on the phone and the desktop:

- [ ] The page opens, no "Zapisywane tylko w tej przeglądarce" chip, Dziś renders.
- [ ] Plan → open Monday 2027-01-04 (preview of a plan day) → "Anki na dziś": "Słowa dnia z Anki" is three lines (skill, connector, date), note "przychodzą same… przed 5:45".
- [ ] Plan → open Friday 2027-01-08: "Podsumowanie z Anki" is three lines; note "piątek po 20:00".
- [ ] Tydzień → "Moje błędy" → drill prompt starts part 1 with "We talk in voice mode. Say a short sentence in Polish once, slowly".
- [ ] If a catch-up banner shows: its prompt has the `Overused` and `Mine / Better` lines.
- [ ] Zasady: new "Od 4 stycznia" entry; "Anki: co wpisywać" has no import and no 5–10; its "Karty z rozmowy" prompt starts the choice with the 3 Better sentences; "Nagrania ElevenLabs w Anki" is the short text without a script; "Gotowiec" names only `nagranie_gotowca.py`; "Po rozmowie" has no import file.
- [ ] Copy "Słowa dnia z Anki" from the Monday preview into a new chat on the phone: the skill runs and writes `anki` (dated Sunday), no day document changes.

Monday 2027-01-04, from 5:45:

- [ ] "5 do użycia": proposals from today, label "ostatnie pomyłki, świeże karty i frazy, które znasz…", `passive` items marked "znasz, jeszcze nieużyta", the line "Dziś w Anki: …".
- [ ] Sync warning: shows if no review was synced since Saturday evening (see "Known"); after syncing AnkiDroid and typing "słowa dnia z Anki" it goes away.

One weekday that week (2 minutes, also tests typing by hand):

- [ ] Pause "Today's phrases" in claude.ai the evening before. After 5:45 "5 do użycia" shows "Propozycje z Anki nie są z dzisiaj (ostatnie: <yesterday>)". Type "słowa dnia z Anki": the warning goes, today's proposals show. Resume the task.

Friday 2027-01-08 or Saturday 2027-01-09:

- [ ] After saving next week's replacement card, "Zamienniki z karty do Anki" shows under it; pasted into a chat it adds one card per alternative (`zamiennik t<N>`, note "zamiast: …"), skips known ones, records audio.
- [ ] The summary is in the tracker after 20:00 without asking (roadmap M6 "Done when").

**Roll back:** republish the live file saved in step 1 (`publish_files` or `publish_version`, `base_version` = the current id). The page stores nothing new, so nothing in the database needs a fix.
