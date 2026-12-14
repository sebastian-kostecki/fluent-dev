# Scheduled tasks for M6 (draft)

The two tasks of [claude.md](../../context/foundation/claude.md), "Scheduled tasks (M6)", ready to paste into claude.ai on the switch day, Sunday 2026-12-20 ([transitions.md](../../context/foundation/transitions.md), M6 checklist step 2). Do not create them before that day.

Both use the skill `slowa-dnia-anki` as pasted on 2026-12-12 ([`claude/skills/slowa-dnia-anki/SKILL.md`](../skills/slowa-dnia-anki/SKILL.md), "Wersja: 2026-12-09 (M4)"). Each prompt names the skill and its part, so it does not depend on the trigger phrase. The skill already holds the tracker id, the document shapes and the rule for running without a person (on an error: write nothing, one line with the error).

## Settings in claude.ai

| | Today's phrases | Weekly summary |
|-|-----------------|----------------|
| Name | Słowa dnia z Anki | Podsumowanie z Anki |
| Repeats | Monday–Friday | Friday |
| Time | 5:20 | 20:00 |
| Time zone | Europe/Warsaw | Europe/Warsaw |
| Connectors on | anki-bridge; the tracker database as in the scheduled-task test of 2026-12-09 | the same |
| Skill | `slowa-dnia-anki` enabled | the same |
| Reads | tracker `use` of today and the last 3 days; anki-bridge `today_status`, `daily_phrases` | anki-bridge `week_stats` (this week and the previous one), `today_status`, `search_notes` (`total`); tracker `use` and `used` of this week |
| Writes | tracker `anki` only | tracker `ankiStats` only |

First runs: Monday 2026-12-21 at 5:20 and Friday 2026-12-25 at 20:00 (Christmas Day; the task runs alone).

## Prompt: Słowa dnia z Anki (Mon–Fri 5:20)

```text
Użyj skilla „slowa-dnia-anki”, część „Słowa dnia”.

To zadanie zaplanowane, bez człowieka: niczego nie pytaj i nie czekaj na odpowiedź. Data: dzisiejsza w strefie Europe/Warsaw.
Czytasz: z trackera „Codzienny angielski” pole „use” z dokumentów dnia z dzisiaj i 3 poprzednich dni; z konektora anki-bridge „today_status” i „daily_phrases”.
Zapisujesz tylko dokument „anki” (najpierw db_get, potem set z ifVersion).
Nigdy nie zmieniaj dokumentów dnia, a zwłaszcza pola „use”: to mój wybór.
Gdy narzędzie anki-bridge albo bazy trackera zwróci błąd: nic nie zapisuj i zakończ jedną linią z nazwą błędu.
```

## Prompt: Podsumowanie z Anki (Fri 20:00)

```text
Użyj skilla „slowa-dnia-anki”, część „Podsumowanie z Anki”.

To zadanie zaplanowane, bez człowieka: niczego nie pytaj i nie czekaj na odpowiedź. Data: dzisiejsza w strefie Europe/Warsaw.
Czytasz: z konektora anki-bridge „week_stats” dla tego tygodnia (od poniedziałku do dziś) i dla poprzedniego tygodnia, „today_status” i „search_notes” (tylko „total”); z trackera „Codzienny angielski” pola „use” i „used” z dokumentów dnia tego tygodnia.
Zapisujesz tylko dokument „ankiStats” (najpierw db_get, potem set z ifVersion).
Nigdy nie zmieniaj dokumentów dnia (ani „use”, ani „used”, ani innych pól).
Gdy narzędzie anki-bridge albo bazy trackera zwróci błąd: nic nie zapisuj i zakończ jedną linią z nazwą błędu.
```

## After creating them

- Run each task once by hand in claude.ai ("Run now", if offered), on Sunday: "Słowa dnia" writes `anki` dated Sunday (the tracker shows it on no day, harmless); "Podsumowanie" writes `ankiStats` for the week of 2026-12-14. Check that no day document changed (`use` of Friday and Saturday as before).
- Monday from 5:45 and Friday after 20:00: roadmap M6 "Done when"; the tracker-side checks are in [`tracker-m6.md`](tracker-m6.md), "Manual test".
- **Go back when** a task misses two mornings in a row, writes proposals for the wrong date, or changes a day's `use`: pause or delete the tasks and type the requests by hand ([transitions.md](../../context/foundation/transitions.md), M6).
