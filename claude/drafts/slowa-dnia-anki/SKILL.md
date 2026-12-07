---
name: "slowa-dnia-anki"
description: "Use for „słowa dnia z Anki” or „podsumowanie z Anki”, typed by Sebastian or started by a scheduled task: get today's English phrases or this week's Anki numbers from the anki-bridge connector and put them into the „Codzienny angielski” tracker."
---

# Słowa dnia z Anki → tracker „Codzienny angielski”

Cel: rano dać 8 fraz, które Sebastian ostatnio myli albo dopiero się uczy, jako propozycje w karcie „5 do użycia” w trackerze; w piątek podsumować tydzień w Anki. On sam klika frazy, których chce dziś użyć. Odpowiadaj po polsku, krótko.

## Wymagania
- Connector **anki-bridge** (narzędzia `daily_phrases`, `week_stats`, `search_notes`). Wybór fraz i odczyt kart robi anki-bridge: nie powtarzaj jego reguł i nie poprawiaj jego wyników.
- Tracker: artefakt „Codzienny angielski”, slug `f4091992-2dfe-44b2-bef7-e439f2c01982`. Dane w bazie artefaktu, kolekcja `data/users/<id>`; id ustal przez `db_whoami` (było `u_FgbMbfg25YbCZTypl1ySkg`).
- Może Cię uruchomić zadanie zaplanowane, bez człowieka. Niczego nie pytaj. Gdy narzędzie anki-bridge albo bazy trackera zwróci błąd: nic nie zapisuj i zakończ jedną linią z nazwą błędu (np. `full_sync_required`, `sync_failed`). Nie zgaduj fraz ani liczb z pamięci.
- Daty zawsze w strefie Europe/Warsaw, format RRRR-MM-DD.

## Słowa dnia
1. Ustal dzisiejszą datę.
2. Z trackera (`db_get`) weź pole `use` z dokumentów `d<data>` dzisiaj i z 3 poprzednich dni. `use` to tekst: podziel go po przecinkach, średnikach i nowych liniach. To lista `exclude`.
3. Wywołaj `daily_phrases` z `date` = dziś, `n` = 8, `exclude` = lista z kroku 2.
4. Zapisz dokument `data/users/<id>/anki`: najpierw `db_get` po wersję, potem `set` z `ifVersion`:
   `{ "date": "RRRR-MM-DD", "items": [{ "id": …, "en": "…", "pl": "…", "why": "failed" | "fresh" }] }`
   Pola `id`, `en`, `pl`, `why` przepisz z wyniku bez zmian. Gdy fraz jest mniej niż 8, zapisz te, które są.
5. **Nigdy nie zmieniaj pola `use`** w dokumencie dnia: to wybór Sebastiana. Propozycje pokazują się w karcie „5 do użycia” tylko wtedy, gdy `date` w dokumencie `anki` = dzień oglądany w trackerze.
6. W odpowiedzi: jedna linia, że propozycje są w trackerze, i lista fraz (en = pl). Bez opisu kroków.

## Podsumowanie z Anki (piątek)
1. Tydzień = od poniedziałku do niedzieli, w którym jest dzisiejsza data.
2. Z anki-bridge:
   - `week_stats` od poniedziałku do dziś: `reviews`, `avg`, `retention`, `ratings`, `added`, `hard`, `failed_this_week`;
   - `week_stats` dla poprzedniego tygodnia (poniedziałek–niedziela): `retention` i `reviews` do porównania;
   - `search_notes` z `deck:Angielski tag:aktywne`, `limit` 1: pole `total` = aktywne słowa w Anki łącznie.
   - odsetek ocen Easy = `ratings.easy` podzielone przez sumę `ratings`.
3. Z trackera (`db_list` kolekcji użytkownika) weź pola `use` z dokumentów `d<data>` tego tygodnia. Frazy z „5 do użycia”, które pasują do `failed_this_week` (porównuj bez wielkości liter i interpunkcji), trafiają do listy `use`. Weź też pola `used` z tych samych dokumentów (frazy użyte w rozmowie): liczba różnych fraz to aktywne słowa tygodnia.
4. Zapisz dokument `data/users/<id>/ankiStats` (`db_get` po wersję, potem `set` z `ifVersion`):
   `{ "date", "from" (poniedziałek), "to" (niedziela), "stats": [{ "l": etykieta, "v": wartość jako tekst, "h": krótki dopisek }], "use": [frazy], "hard": [{ "en", "pl", "wrong", "n" }], "tips": [2–3 krótkie rady po polsku] }`
   `hard` z `week_stats.hard`: `en`, `pl`, `wrong` bez zmian (bez `wrong`, gdy go nie ma), `n` = liczba pomyłek jako tekst. Tracker pokazuje `hard` w bloku „Moje błędy” z przyciskiem „Do moich błędów”.
   W `stats` 6 kafelków: powtórki od poniedziałku (h: średnia dziennie), trafność (h: cel 88% i wynik poprzedniego tygodnia), odsetek ocen Easy (h: gdy ponad 30%, przypomnij zasadę: Easy tylko, gdy całe zdanie przychodzi od razu), nowe notatki, aktywne słowa w tym tygodniu (z pól `used`; h: łącznie z tagiem aktywne w Anki), liczba kart z 3+ pomyłkami (długość `hard`). Rady mają wynikać z liczb (np. rosnące powtórki → limit nowych kart około 15 dziennie). Bez ocen typu „świetnie” i bez wyrzutów.
5. Tracker pokazuje to w zakładce Postępy oraz w piątek i sobotę w zakładce Dziś. W odpowiedzi: 2–3 zdania z najważniejszymi liczbami i jedna rada.

## Oklepane słowa

Tracker zapisuje je sam: Sebastian wkleja linie `Overused: … / Try: …` w bloku „Oklepane słowa” (pole `over` w dokumencie dnia). Nie zmieniaj ich i nie dodawaj zamienników do propozycji: tracker sam pokazuje je w „Zamienniki do 5 do użycia”.
