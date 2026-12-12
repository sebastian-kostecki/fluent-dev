---
name: "slowa-dnia-anki"
description: "Use for „słowa dnia z Anki” or „podsumowanie z Anki”, typed by Sebastian or started by a scheduled task: get today's English phrases and Anki load, or this week's Anki numbers, from the anki-bridge connector and put them into the „Codzienny angielski” tracker."
---

# Słowa dnia z Anki → tracker „Codzienny angielski”

Wersja: 2026-12-09 (M4).

Cel: rano dać 8 fraz (te, które Sebastian ostatnio myli albo dopiero się uczy, i kilka, które zna z kart, ale jeszcze ich nie użył w rozmowie) jako propozycje w karcie „5 do użycia” w trackerze; w piątek podsumować tydzień w Anki. On sam klika frazy, których chce dziś użyć. Odpowiadaj po polsku, krótko.

## Wymagania
- Connector **anki-bridge** (narzędzia `daily_phrases`, `today_status`, `week_stats`, `search_notes`). Wybór fraz i odczyt kart robi anki-bridge: nie powtarzaj jego reguł i nie poprawiaj jego wyników.
- Tracker: artefakt „Codzienny angielski”, slug `f4091992-2dfe-44b2-bef7-e439f2c01982`. Dane w bazie artefaktu, kolekcja `data/users/<id>`; id ustal przez `db_whoami` (było `u_FgbMbfg25YbCZTypl1ySkg`).
- Może Cię uruchomić zadanie zaplanowane, bez człowieka. Niczego nie pytaj. Gdy narzędzie anki-bridge albo bazy trackera zwróci błąd: nic nie zapisuj i zakończ jedną linią z nazwą błędu (np. `full_sync_required`, `sync_failed`). Nie zgaduj fraz ani liczb z pamięci.
- Daty zawsze w strefie Europe/Warsaw, format RRRR-MM-DD.

## Słowa dnia
1. Ustal dzisiejszą datę.
2. Z trackera (`db_get`) weź pole `use` z dokumentów `d<data>` dzisiaj i z 3 poprzednich dni. `use` to tekst: podziel go po przecinkach, średnikach i nowych liniach. To lista `exclude`.
3. Wywołaj `today_status` (bez parametrów). Gdy `last_review` jest `null` albo starszy niż 36 godzin, telefon mógł się nie zsynchronizować i wczorajsze pomyłki mogą nie być widoczne. To nie jest błąd: rób dalej, tylko dodaj ostrzeżenie w kroku 7.
4. Wywołaj `daily_phrases` z `date` = dziś, `n` = 8, `exclude` = lista z kroku 2.
5. Zapisz dokument `data/users/<id>/anki`: najpierw `db_get` po wersję, potem `set` z `ifVersion`:
   `{ "date": "RRRR-MM-DD", "items": [{ "id": …, "en": "…", "pl": "…", "why": "failed" | "fresh" | "passive" }], "today": { "review": …, "new": …, "overdue": … }, "lastReview": "…" | null }`
   Pola `id`, `en`, `pl`, `why` przepisz z wyniku `daily_phrases` bez zmian. Gdy fraz jest mniej niż 8, zapisz te, które są. `today` z `today_status`: `review` = `queue.review` + `queue.learning`, `new` = `queue.new`, `overdue` = `overdue`; `lastReview` = `last_review`. Tracker na razie pokazuje tylko `en` i `pl`; pozostałe pola są dla następnej wersji trackera.
6. **Nigdy nie zmieniaj pola `use`** w dokumencie dnia: to wybór Sebastiana. Propozycje pokazują się w karcie „5 do użycia” tylko wtedy, gdy `date` w dokumencie `anki` = dzień oglądany w trackerze.
7. W odpowiedzi, bez opisu kroków:
   - jedna linia, że propozycje są w trackerze;
   - lista fraz (en = pl); przy `passive` dopisz „(znasz, jeszcze nieużyta)”;
   - jedna linia: „Dziś w Anki: R do powtórki (w tym Z zaległych), N nowych”;
   - gdy krok 3 dał ostrzeżenie: „Ostatnia powtórka w Anki: <data i godzina w Europe/Warsaw>. Jeśli od tego czasu powtarzałeś na telefonie, zsynchronizuj AnkiDroid i poproś o słowa dnia jeszcze raz.”

## Podsumowanie z Anki (piątek)
1. Tydzień = od poniedziałku do niedzieli, w którym jest dzisiejsza data.
2. Z anki-bridge:
   - `week_stats` od poniedziałku do dziś: `reviews`, `avg`, `minutes`, `retention`, `retention_young`, `retention_mature`, `ratings`, `added`, `hard`, `failed_this_week`, a gdy są w wyniku (od M5): `mature`, `by_deck`, `by_note_type`;
   - `week_stats` dla poprzedniego tygodnia, od poniedziałku do tego samego dnia tygodnia co dziś (w piątek: poniedziałek–piątek), żeby porównywać tyle samo dni: `reviews`, `minutes`, `retention`, `retention_mature`. Nie używaj pola `prev_week`: obejmuje dni tuż przed poniedziałkiem, nie poprzedni tydzień;
   - `today_status`: `new_waiting` (nowe karty, które jeszcze czekają na pierwszą naukę);
   - `search_notes` z `deck:Angielski tag:aktywne`, `limit` 1: pole `total` = aktywne słowa w Anki łącznie;
   - odsetek ocen Easy = `ratings.easy` podzielone przez sumę `ratings`.
   Trafność `null` (brak odpowiedzi na karty powtórkowe) pokazuj jako „brak”.
3. Z trackera (`db_list` kolekcji użytkownika) weź pola `use` z dokumentów `d<data>` tego tygodnia. Frazy z „5 do użycia”, które pasują do pola `en` w `failed_this_week` (porównuj bez wielkości liter i interpunkcji), trafiają do listy `use`. Weź też pola `used` z tych samych dokumentów (frazy użyte w rozmowie): liczba różnych fraz to aktywne słowa tygodnia.
4. Zapisz dokument `data/users/<id>/ankiStats` (`db_get` po wersję, potem `set` z `ifVersion`):
   `{ "date", "from" (poniedziałek), "to" (niedziela), "stats": [{ "l": etykieta, "v": wartość jako tekst, "h": krótki dopisek }], "use": [frazy], "hard": [{ "en", "pl", "wrong", "n" }], "tips": [2–3 krótkie rady po polsku] }`
   `hard` z `week_stats.hard`: `en`, `pl`, `wrong` bez zmian (bez `wrong`, gdy go nie ma), `n` = `lapses` (liczba pomyłek) jako tekst. Tracker pokazuje `hard` w bloku „Moje błędy” z przyciskiem „Do moich błędów”.
   W `stats` 7 kafelków, w tej kolejności (gdy `week_stats` nie zwraca `mature`, pomiń kafelek 5 i zapisz 6):
   1. powtórki od poniedziałku (h: średnia dziennie i minuty w tygodniu, minuty poprzedniego tygodnia);
   2. trafność (v: `retention`; h: dojrzałe `retention_mature` przy celu 88%, młode `retention_young`, poprzedni tydzień);
   3. odsetek ocen Easy (h: gdy ponad 30%, przypomnij zasadę: Easy tylko, gdy całe zdanie przychodzi od razu);
   4. nowe notatki (h: ile nowych kart czeka, `new_waiting`);
   5. dojrzałe notatki (v: `mature.end`; h: zmiana w tym tygodniu, `mature.end` − `mature.start`, ze znakiem);
   6. aktywne słowa w tym tygodniu (z pól `used`; h: łącznie z tagiem aktywne w Anki);
   7. karty z 3+ pomyłkami łącznie (długość `hard`; h: „od początku nauki, nie z tego tygodnia”, a gdy jest ich 10, „pokazuję 10 najtrudniejszych”, bo anki-bridge zwraca najwyżej 10).
   Rady mają wynikać z liczb, na przykład:
   - rosnące powtórki albo minuty, albo `new_waiting` większe niż tydzień nauki → limit nowych kart około 15 dziennie albo mniej kart z rozmów;
   - trafność dojrzałych poniżej 88% → mniej Easy, trudne karty do „Moich błędów”;
   - gdy wynik ma `by_deck` / `by_note_type`: talia albo typ notatki z co najmniej 20 powtórkami i trafnością o 5 punktów lub więcej niższą od całości → nazwij to źródło kart (np. karty z luką, karty z rozmów).
   Bez ocen typu „świetnie” i bez wyrzutów.
5. Tracker pokazuje to w zakładce Postępy oraz w piątek i sobotę w zakładce Dziś. W odpowiedzi: 2–3 zdania z najważniejszymi liczbami i jedna rada.

## Oklepane słowa

Tracker zapisuje je sam: Sebastian wkleja linie `Overused: … / Try: …` w bloku „Oklepane słowa” (pole `over` w dokumencie dnia). Nie zmieniaj ich i nie dodawaj zamienników do propozycji: tracker sam pokazuje je w „Zamienniki do 5 do użycia”.
