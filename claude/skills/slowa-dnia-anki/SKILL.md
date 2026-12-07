---
name: "slowa-dnia-anki"
description: "Use when Sebastian asks for „słowa dnia z Anki” or „podsumowanie z Anki”: pick today's hard or fresh English phrases from his Anki deck, or summarise his Anki week, and put it into his „Codzienny angielski” tracker."
---

# Słowa dnia z Anki → tracker „Codzienny angielski”

Cel: rano wybrać 8 fraz, które Sebastian ostatnio myli albo dopiero się uczy, i pokazać je w karcie „5 do użycia” w trackerze. On klika te, których chce dziś użyć w rozmowie z AI. Odpowiadaj po polsku, krótko.

## Wymagania
- Anki desktop musi być otwarte (AnkiConnect + serwer MCP „Anki MCP Server” na jego komputerze z Windows). Jeśli narzędzia Anki nie odpowiadają, poproś o otwarcie Anki i nie zgaduj fraz z pamięci.
- Tracker: artefakt „Codzienny angielski”, slug `f4091992-2dfe-44b2-bef7-e439f2c01982`. Dane w bazie artefaktu, kolekcja `data/users/<id>`; id ustal przez `db_whoami` (było `u_FgbMbfg25YbCZTypl1ySkg`).

## Kroki
1. Ustal dzisiejszą datę (lokalną) w formacie RRRR-MM-DD.
2. W Anki (`findNotes`) pobierz kandydatów, tylko frazy i słówka, nie karty z błędami:
   - trudne: `deck:Angielski -is:suspended -is:new -"note:Luka + Audio" rated:7:1 (tag:slowa OR tag:slowo OR tag:zwrot OR tag:zwroty OR tag:fraza OR tag:lacznik OR tag:zamiennik OR tag:brakowalo OR tag:naturalniej OR tag:kolokacja)`
   - świeże: to samo, ale `prop:ivl<21` zamiast `rated:7:1`.
   Szczegóły notatek przez `notesInfo` (maks. 100 ID naraz). Karty z luką (`Luka + Audio`) nie są kandydatami.
3. Z każdej karty weź `en` i `pl`:
   - karta zdaniowa ma na odwrocie frazę kluczową: `<small><b>fraza</b> = znaczenie</small>`. Wtedy `en` = ta fraza, `pl` = znaczenie po „=”. Nie bierz całego zdania z pierwszego pogrubienia;
   - inaczej `en` = pierwsze pogrubienie na odwrocie (bez przykładu i HTML), `pl` = pierwsza linia przodu (bez „Powiedz po angielsku”, bez podpowiedzi w nawiasie i HTML);
   - w `en` nie może być przecinka ani średnika (tracker dzieli listę „5 do użycia” po obu): w zdaniu je usuń, między wariantami wstaw „ / ”.
4. Wybierz 8 propozycji:
   - najpierw trudne (pomyłka w ostatnich 7 dniach), potem świeże;
   - co najmniej 5 z 8 to połączenia wyrazów (phrasal verbs, kolokacje, stałe zwroty, nie całe zdania), przydatne w rozmowie o pracy, rodzinie i codzienności;
   - pomiń frazy, które były w `use` w dokumentach `d<data>` z ostatnich 3 dni (sprawdź `db_get`), oraz te z dzisiejszego `use`; porównuj bez wielkości liter i interpunkcji.
5. Zapisz dokument `data/users/<id>/anki` przez `db_write`:
   `{ "date": "RRRR-MM-DD", "items": [{ "en": "…", "pl": "…", "why": "pomyłka w ostatnim tygodniu" | "świeża karta" }] }`
   Dokument już istnieje, więc najpierw `db_get` po wersję i użyj `set` z `ifVersion`.
6. **Nigdy nie zmieniaj pola `use`** w dokumencie dnia: to wybór Sebastiana. Propozycje pokazują się w karcie „5 do użycia” tylko wtedy, gdy `date` w dokumencie `anki` = dzień oglądany w trackerze.
7. W odpowiedzi: jedna linia, że propozycje są w trackerze, i lista 8 fraz (en = pl). Bez opisu kroków.

## Podsumowanie z Anki (zwykle w piątek)

Gdy Sebastian pisze „podsumowanie z Anki”:
1. Tydzień = od poniedziałku do niedzieli, w którym jest dzisiejsza data.
2. Zbierz dane z Anki:
   - `review_stats` od poniedziałku (cała kolekcja) i dla poprzedniego tygodnia, do porównania: liczba powtórek, średnia dziennie, trafność (`retention.overall`).
   - nowe notatki: `findNotes` z `deck:Angielski added:N` (N = dni od poniedziałku włącznie z dziś).
   - karty, które ciągle wracają: `deck:Angielski -is:suspended prop:lapses>=3`, a ich treść przez `notesInfo` (en i pl jak w kroku 3 słów dnia; karty z luką niżej).
   - oblane w tym tygodniu: `deck:Angielski -is:suspended rated:N:1`.
   - odsetek ocen Easy w tym tygodniu: z `review_stats`, `retention.by_rating.easy` podzielone przez sumę wszystkich ocen.
   - aktywne słowa w Anki: `findNotes` z `deck:Angielski tag:aktywne` (liczba łącznie).
3. Z trackera (`db_list` kolekcji użytkownika) weź pola `use` z dokumentów `d<data>` tego tygodnia. Frazy z „5 do użycia”, które pasują do kart oblanych w tym tygodniu, trafiają do listy `use`. Weź też pola `used` z tych samych dokumentów (frazy, których Sebastian użył w rozmowie): liczba różnych fraz to aktywne słowa tygodnia.
4. Zapisz dokument `data/users/<id>/ankiStats` (`db_get` po wersję, potem `set` z `ifVersion`):
   `{ "date", "from" (poniedziałek), "to" (niedziela), "stats": [{ "l": etykieta, "v": wartość jako tekst, "h": krótki dopisek }], "use": [frazy], "hard": [{ "en", "pl", "wrong", "n": "3+" }], "tips": [2–3 krótkie rady po polsku] }`
   W `hard`: `wrong` = przekreślony tekst po „Nie:” z odwrotu karty, jeśli jest, inaczej pomiń pole. Dla kart z luką (typ Luka + Audio) `en` = pełne zdanie z pola Audio, `pl` = pole Podpowiedz. Tracker pokazuje `hard` w bloku „Moje błędy” z przyciskiem „Do moich błędów”.
   W `stats` 6 kafelków: powtórki od poniedziałku (h: średnia dziennie), trafność (h: cel 88% i wynik poprzedniego tygodnia), odsetek ocen Easy (h: gdy ponad 30%, przypomnij zasadę: Easy tylko, gdy całe zdanie przychodzi od razu), nowe notatki, aktywne słowa w tym tygodniu (z pól `used`; h: łącznie z tagiem aktywne w Anki), liczba kart z 3+ pomyłkami. Rady mają wynikać z liczb (np. rosnące powtórki → limit nowych kart około 15 dziennie). Bez ocen typu „świetnie” i bez wyrzutów.
5. Tracker pokazuje to w zakładce Postępy oraz w piątek i sobotę w zakładce Dziś. W odpowiedzi: 2–3 zdania z najważniejszymi liczbami i jedna rada.

## Oklepane słowa

Tracker zapisuje je sam: Sebastian wkleja linie `Overused: … / Try: …` w bloku „Oklepane słowa” (pole `over` w dokumencie dnia). Nie zmieniaj ich i nie dodawaj zamienników do propozycji: tracker sam pokazuje je w „Zamienniki do 5 do użycia”.