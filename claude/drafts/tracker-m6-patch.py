#!/usr/bin/env python3
"""Apply the M6 tracker changes to a live tracker HTML.

Usage: patch_m6.py <live.html> <out.html>
Every change is an exact replacement that must match once; the script stops
on the first one that does not, so a changed base shows where to re-apply.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()


def rep(tag, old, new):
    global html
    n = html.count(old)
    if n != 1:
        sys.exit(f"{tag}: expected 1 match, found {n}")
    html = html.replace(old, new)


def cut(tag, start, end):
    """Replace html[start .. end) (end marker kept) - both markers unique."""
    global html
    for m in (start, end):
        if html.count(m) != 1:
            sys.exit(f"{tag}: marker not unique: {m[:60]!r}")
    i, j = html.index(start), html.index(end)
    if j < i:
        sys.exit(f"{tag}: end before start")
    return i, j


# ---- C1. Thin "słowa dnia" and "podsumowanie" prompts (ANKI_HOW) ----
rep("C1a ANKI_HOW",
    'const ANKI_HOW = `Use the Anki tools in this chat (Anki MCP: findNotes, addNotes, sync). My Anki desktop must be open. If you can\'t use them here, say so in one sentence and stop: don\'t make a file.`;',
    'const ANKI_HOW = `Use the anki-bridge connector in this chat. It works from any device, my computer can be off. If you can\'t use it here, or you don\'t have the skill "slowa-dnia-anki", say so in one sentence and stop.`;')

i, j = cut("C1b ankiDayPrompt", "function ankiDayPrompt(date) {", "function ankiStatsPrompt(date) {")
html = html[:i] + '''function ankiDayPrompt(date) {
  return `Słowa dnia z Anki: use the skill "slowa-dnia-anki", part "Słowa dnia", and put today's phrases into my English tracker. Answer in Polish, briefly.
${ANKI_HOW}
Today: ${date}.`;
}
''' + html[j:]

i, j = cut("C1c ankiStatsPrompt", "function ankiStatsPrompt(date) {", "/* karta „Anki na dziś”: co i kiedy dodać do Anki, z gotowymi promptami */")
html = html[:i] + '''function ankiStatsPrompt(date) {
  return `Podsumowanie z Anki: use the skill "slowa-dnia-anki", part "Podsumowanie z Anki", and put this week's summary into my English tracker. Answer in Polish.
${ANKI_HOW}
Today: ${date}.`;
}
''' + html[j:]

# ---- C2. UI notes: proposals and the summary arrive by themselves ----
rep("C2a ap-dzien",
    'item("ap-dzien", "Słowa dnia z Anki", "rano, przed „5 do użycia”", ankiDayPrompt(date || today()), "Claude wybierze z Anki frazy, które ostatnio sprawiały trudność, i pokaże je jako propozycje w karcie „5 do użycia”.");',
    'item("ap-dzien", "Słowa dnia z Anki", "ręcznie, tylko do odświeżenia", ankiDayPrompt(date || today()), "Od poniedziałku do piątku propozycje przychodzą same: zadanie w Claude wpisuje je do „5 do użycia” przed 5:45. Prompt jest na wypadek, gdy ich nie ma albo gdy po synchronizacji telefonu chcesz je odświeżyć.");')
rep("C2b ap-stats",
    'item("ap-stats", "Podsumowanie z Anki", "piątek, po sparringu", ankiStatsPrompt(date || today()), "Wynik pojawi się w karcie „Anki: podsumowanie tygodnia” i w Postępach.");',
    'item("ap-stats", "Podsumowanie z Anki", "ręcznie, tylko do odświeżenia", ankiStatsPrompt(date || today()), "Podsumowanie przychodzi samo w piątek po 20:00, do karty „Anki: podsumowanie tygodnia” i do Postępów. Prompt jest na wypadek, gdy go nie ma albo gdy chcesz je wcześniej.");')
rep("C2c ankiDayBlock",
    '<p class="muted" style="font-size:14px">Kopiujesz prompt i wklejasz w rozmowie z Claude na komputerze, przy otwartym Anki. Claude sam doda karty i zsynchronizuje Anki. Bez plików i bez importu.</p>',
    '<p class="muted" style="font-size:14px">Kopiujesz prompt i wklejasz w rozmowie z Claude, na telefonie albo na komputerze: Claude używa konektora anki-bridge, Anki nie musi być otwarte. Karty trafiają prosto do Anki z nagraniami ElevenLabs, bez plików i bez importu. Słowa dnia i piątkowe podsumowanie przychodzą same.</p>')
rep("C2d ankiStatsBlock empty",
    'Napisz Claude na komputerze, przy otwartym Anki: „podsumowanie z Anki”. Powtórki, trafność, nowe karty i karty, które ciągle wracają, pojawią się tutaj.',
    'Podsumowanie przychodzi samo w piątek po 20:00: powtórki, trafność, nowe karty i karty, które ciągle wracają. Wcześniej albo żeby odświeżyć: napisz Claude „podsumowanie z Anki”.')
rep("C2e gotowiec note",
    'Gdy wkleisz prompt w rozmowie z Claude na komputerze, przy otwartym Anki, karty trafią prosto do Anki zamiast pliku.',
    'Gdy w rozmowie z Claude działa konektor anki-bridge, karty trafią prosto do Anki, z nagraniami, zamiast pliku.')

# ---- C3. "5 do użycia": proposals from the anki document ----
i, j = cut("C3 ankiPart", "/* propozycje z Anki: Claude zapisuje je w dokumencie \"anki\"", "document.addEventListener(\"click\", e => {\n  const b = e.target.closest(\"[data-anki-add]\");")
html = html[:i] + '''/* propozycje z Anki: skill slowa-dnia-anki (zadanie zaplanowane pon.–pt. 5:20 albo ręcznie) zapisuje je w dokumencie "anki" kolekcji użytkownika:
   { date, items: [{ id, en, pl, why: failed | fresh | passive }], today: { review, new, overdue }, lastReview }.
   Kliknięcie dopisuje frazę do dzisiejszego „5 do użycia” (log.use). */
const ANKI_STALE_H = 36;
function ankiPart(date, list, previewing) {
  if (previewing) return "";
  const a = state.anki, now = new Date(), isToday = date === today();
  const fresh = !!a && a.date === date;
  if (!fresh) {
    const wd = fromYmd(date).getDay(), early = now.getHours() * 60 + now.getMinutes() < 5 * 60 + 45;
    if (isToday && wd >= 1 && wd <= 5 && !early)
      return `<div class="banner sun"><span><b>Propozycje z Anki nie są z dzisiaj</b>${a && a.date ? ` (ostatnie: ${esc(a.date)})` : ""}. Poranne zadanie mogło nie zadziałać. Napisz Claude „słowa dnia z Anki” albo skopiuj prompt „Słowa dnia z Anki”.</span></div>`;
    return `<p class="muted" style="font-size:14px">Propozycje z Anki przychodzą same od poniedziałku do piątku, przed 5:45. Żeby je odświeżyć, napisz Claude „słowa dnia z Anki”.</p>`;
  }
  const items = Array.isArray(a.items) ? a.items : [];
  const have = new Set(list.map(x => x.toLowerCase()));
  const full = list.length >= 8;
  const out = [];
  if (isToday && a.lastReview !== undefined) {
    const t = a.lastReview ? Date.parse(a.lastReview) : NaN;
    if (!(t > 0) || now - t > ANKI_STALE_H * 3600 * 1000) {
      const when = t > 0 ? new Date(t).toLocaleString("pl-PL", { timeZone: "Europe/Warsaw", day: "numeric", month: "long", hour: "2-digit", minute: "2-digit" }) : "brak";
      out.push(`<div class="banner sun"><span><b>Ostatnia powtórka w Anki: ${esc(when)}.</b> Jeśli od tego czasu powtarzałeś na telefonie, zsynchronizuj AnkiDroid i poproś o słowa dnia jeszcze raz: wczorajsze pomyłki mogą nie być w propozycjach.</span></div>`);
    }
  }
  if (items.length) out.push(`<div><p class="lbl">Z Anki: ostatnie pomyłki, świeże karty i frazy, które znasz, ale jeszcze ich nie użyłeś</p>
    <div class="fchips">${items.map(it => { const en = String(it.en || ""), on = have.has(en.toLowerCase()); return `<button type="button" data-anki-add="${esc(en)}" data-date="${date}" ${on || full ? "disabled" : ""}>${on ? "✓" : "+"} <b lang="en">${esc(en)}</b> <span class="muted">${esc(it.pl || "")}${it.why === "passive" ? " · znasz, jeszcze nieużyta" : ""}</span></button>`; }).join("")}</div>
    <span class="muted" style="font-size:14px">Kliknij, żeby dodać do dzisiejszej listy. Wybierz te, które naprawdę chcesz dziś powiedzieć.</span></div>`);
  else out.push(`<p class="muted" style="font-size:14px">Anki nie ma dziś propozycji.</p>`);
  const q = a.today;
  if (q && typeof q === "object" && [q.review, q.new].some(n => typeof n === "number"))
    out.push(`<span class="muted" style="font-size:14px">Dziś w Anki: ${Number(q.review) || 0} do powtórki${Number(q.overdue) ? ` (w tym ${Number(q.overdue)} zaległych)` : ""}, ${Number(q.new) || 0} nowych.</span>`);
  return out.join("\\n    ");
}
''' + html[j:]

# ---- C4. Friday: alternatives from next week's replacement card to Anki ----
rep("C4a swapnext prompt",
    '''<span class="muted" style="font-size:14px">Od poniedziałku trafi do porannego czytania i do promptów rozmowy.</span></div></div>` : ""}''',
    '''<span class="muted" style="font-size:14px">Od poniedziałku trafi do porannego czytania i do promptów rozmowy.</span></div>${nextSaved && parseSwap(nextSaved).some(o => o.t.length) ? promptTool("prompt-swap-anki", "Zamienniki z karty do Anki", swapAnkiPrompt(nwi, parseSwap(nextSaved)), "Po zapisaniu karty wklej w rozmowie z Claude. Każdy zamiennik dostanie kartę ze zdaniem o Tobie i z nagraniem. Te, które już masz, Claude pominie.") : ""}</div>` : ""}''')
rep("C4b swapTask sub",
    'Popraw zamienniki, które brzmią sztucznie, i zapisz kartę. 5–8 słów wystarczy.", m: 5, k: "swk" }',
    'Popraw zamienniki, które brzmią sztucznie, i zapisz kartę. 5–8 słów wystarczy. Potem prompt pod kartą doda zamienniki do Anki.", m: 5, k: "swk" }')
rep("C4c swapAnkiPrompt",
    "/* od 10.12.2026: po rozmowie Claude sam zapisuje w trackerze użyte słowa, linie Overused, wynik i błędy */",
    '''/* od M6 (21.12.2026): zamienniki z zapisanej karty na następny tydzień do Anki; samo oklepane słowo nigdy nie dostaje karty */
function swapAnkiPrompt(nwi, items) {
  const list = items.filter(o => o.t.length).map(o => `- ${o.w} → ${o.t.join(" | ")}`).join("\\n");
  return `Add the alternatives from my replacement card for next week to my Anki. I'm a PHP developer from Poland, my English is A2.
${ANKI_ADD}

Deck: Angielski::Z rozmów. One card for each alternative below. Never make a card for the overused word itself.
Each card: the alternative inside one short, natural sentence about my life, my family or my work (max about 12 words), the way I'd say it in a conversation.
Each card is a basic card with a key, plain text, no HTML: native = the natural Polish sentence, en = the English sentence, key = {en: the alternative, native: its Polish meaning}, hint = "użyj: <the alternative>", note = "zamiast: <the overused word>".
Tags: zamiennik t${nwi + 1}.
${ANKI_AUDIO}
Then show a short table: English | Polish | added or skipped, and one line: recordings done or how many failed. No other text.

My card (overused word → alternatives):
${list}`;
}
/* od 10.12.2026: po rozmowie Claude sam zapisuje w trackerze użyte słowa, linie Overused, wynik i błędy */''')

# ---- C5. Audit fixes ----
# F04: catch-up conversations get the v4/v5 extras like the daily prompt
rep("C5a catch-up",
    "  const prompt = cd === 5 ? sparPrompt(p.w) : aiPrompt(p.w, packIds(p.wi, p.d <= 5 ? p.d - 1 : (l.pd % 5)).filter(wordToLearn).map(id => WORDS[id].en), cd);",
    "  const x = p.v4 ? { ...v4x(p, null), video: false } : undefined;\n  const prompt = cd === 5 ? sparPrompt(p.w, x) : aiPrompt(p.w, packIds(p.wi, p.d <= 5 ? p.d - 1 : (l.pd % 5)).filter(wordToLearn).map(id => WORDS[id].en), cd, undefined, x);")
# F18: drill part 1 in voice mode
rep("C5b drill voice",
    "const part1 = `Show a short sentence in Polish as text only. Don't say the Polish sentence out loud, just display it. Then I say it in English, out loud.",
    "const part1 = `We talk in voice mode. Say a short sentence in Polish once, slowly and clearly, then stop and wait. I say it in English, out loud.")
# F20: Saturday conversation asks for used phrases once (in Score)
rep("C5c usePart",
    "Ask questions that give me a chance to use them, but don't say them before I do. At the end, tell me which of them I used and which I didn't.`) : \"\";",
    "Ask questions that give me a chance to use them, but don't say them before I do.${x.v5 ? \"\" : \" At the end, tell me which of them I used and which I didn't.\"}`) : \"\";")

# ---- C6. Own word list prompt: add_cards instead of an import file ----
i, j = cut("C6 ankiListPrompt", "function ankiListPrompt() {", "\nconst REC_SCRIPT = ")
html = html[:i] + '''function ankiListPrompt() {
  return `Make Anki cards from my list of English words. The list is at the end of this message. I'm a PHP developer from Poland, my English is A2.
${ANKI_ADD}

First, prepare the list:
- Fix typos and use the base form (went → go, children → child).
- Remove duplicates.
- Keep phrasal verbs and fixed phrases whole (depend on, take care of).
- Irregular verbs: give all three forms (go – went – gone).
- If a word has several meanings, choose the most common one in everyday conversation or in a developer's work. If I added context, use that meaning.
- Leave out words that are rare or not worth learning now.

Deck: Angielski::Słowa. One card per word: the word used in one short, natural sentence (max about 12 words) about my life, my family or my work as a PHP developer, not the word alone. The word in the sentence has the meaning you chose.
Each card is a basic card with a key, plain text, no HTML:
- native: the natural Polish sentence
- en: the English sentence
- key: {en: the word or phrase, native: its Polish meaning, 1–2 meanings, most common first}
- hint: "użyj: <the word or phrase>"
- note (optional): one short note in Polish (a typical mistake of Polish speakers, or a preposition that goes with the word)
- tags: slowa lista + 1 topic tag without Polish letters, e.g. praca, dom, rodzina, czas-wolny
${ANKI_AUDIO}
Then show a short table: English | Polish sentence | added or skipped, one line: recordings done or how many failed, and the words you left out, if any. No other text.

My words:
`;
}''' + html[j:]

# ---- C8. Stop recording when a call records nothing (bridge m5-review-fixes) ----
def rep_all(tag, old, new, count):
    global html
    n = html.count(old)
    if n != count:
        sys.exit(f"{tag}: expected {count} matches, found {n}")
    html = html.replace(old, new)


rep("C8a gotowiec recordings",
    "until it is 0; never pass note_ids.",
    "until it is 0 or a call records nothing (then stop and tell me which failed and why); never pass note_ids.")
rep_all("C8b card recordings",
    "until remaining is 0. Never pass note_ids",
    "until remaining is 0 or a call records nothing (then stop and tell me which failed and why). Never pass note_ids", 2)
rep("C8c gotowiec closing line",
    "Say in one line that the cards are in Anki and the recordings are done.",
    "Say in one line that the cards are in Anki, and whether the recordings are done or some failed.")

# ---- C7. Zasady tab ----
rep("C7a changelog",
    '''html += sec("zmiany", "Zmiany w planie", `<p class="lbl">Od 11 grudnia: słuchanie w pracy</p><ul>''',
    '''html += sec("zmiany", "Zmiany w planie", `<p class="lbl">Od 4 stycznia: słowa dnia i podsumowanie z Anki przychodzą same</p><ul>
<li><b>Od poniedziałku do piątku przed 5:45</b> zadanie w Claude wpisuje propozycje z Anki do „5 do użycia”. Wybierasz z nich jak dotąd. Karta ostrzeże, gdy propozycje nie są z dzisiaj albo gdy telefon dawno się nie synchronizował.</li>
<li><b>W piątek po 20:00</b> podsumowanie z Anki jest w trackerze bez proszenia.</li>
<li><b>Ręcznie nadal działa:</b> „słowa dnia z Anki” i „podsumowanie z Anki”, np. żeby odświeżyć po synchronizacji telefonu.</li>
<li><b>W piątek</b>, po zapisaniu karty zamienników na następny tydzień, prompt pod kartą dodaje jej zamienniki do Anki: każdy w zdaniu o Tobie.</li>
<li><b>Karty idą prosto do Anki</b> (od 14 grudnia): słowa, zwroty tygodnia, karty z rozmowy i z gotowca, przez konektor anki-bridge, z nagraniami ElevenLabs. Bez plików, bez importu i bez skryptu.</li>
<li><b>Dryl w całości w trybie głosowym:</b> w części 1 AI mówi polskie zdanie raz, powoli, i czeka na Twoje angielskie.</li>
</ul><p class="lbl">Od 11 grudnia: słuchanie w pracy</p><ul>''')
rep("C7b slowa import",
    '<li><b>Do Anki trafiają tylko słowa do nauki.</b> Plik pobierasz i importujesz dwa razy w tygodniu: w środę (paczki 1–3) i w piątek (paczki 4–5). Słowa, które wypadną w sobotnim teście, importujesz w kolejną środę.</li>',
    '<li><b>Do Anki trafiają tylko słowa do nauki.</b> Od poniedziałku do piątku, po „Sprawdź się”, prompt w karcie „Anki na dziś” dodaje je jako zdania; w sobotę słowa, które wypadły w teście tygodnia.</li>')
rep("C7c skad brac karty",
    '<ul><li>karty z każdej rozmowy z AI: 5–10 zdań (Twoje poprawione błędy, zdania, których zabrakło, naturalniejsze wersje, zwroty od AI),</li><li>słowa do nauki, czyli te, których nie umiałeś przy sprawdzaniu (przycisk „Plik do Anki”),</li>',
    '<ul><li>karty z każdej rozmowy z AI: 3–5 zdań (zawsze 3 zdania „Better” i najwyżej 2 ważne błędy),</li><li>słowa do nauki, czyli te, których nie umiałeś przy sprawdzaniu (prompt w karcie „Anki na dziś”),</li><li>w poniedziałek zwroty tygodnia i 10 kart z gotowca, w piątek zamienniki z karty na następny tydzień,</li>')
rep("C7d wymowa",
    'Przy powtórce powtórz zdanie na głos po lektorze. Wbudowany głos wystarcza: nagrania ElevenLabs do kart nie są częścią planu (opis dla chętnych w sekcji <a href="#z-nagrania">Nagrania ElevenLabs w Anki</a>).</li>',
    'Karty dodane przez Claude mają też nagranie ElevenLabs w polu Nagranie i grają je zamiast wbudowanego głosu (sekcja <a href="#z-nagrania">Nagrania ElevenLabs w Anki</a>). Przy powtórce powtórz zdanie na głos po lektorze.</li>')
rep("C7e karty z rozmowy",
    '<p>Po rozmowie z AI wklej ten prompt w tej samej rozmowie. Jest też w zakładce „Dziś”, pod promptem dnia. AI wybierze 3–5 najbardziej przydatnych zdań i doda je do talii „Z rozmów” (przód PL, tył EN z notatką, pole Audio do wymowy, tagi typu karty). Bez dostępu do Anki zrobi plik .txt. Wersja z zakładki „Dziś” zapisuje też w trackerze użyte słowa, linie „Overused”, wynik i błędy.</p>',
    '<p>Po rozmowie z AI wklej prompt „Karty z rozmowy” w tej samej rozmowie, po liście błędów. Jest w zakładce „Dziś”, przy zadaniu po rozmowie; niżej ta sama wersja bez danych dnia. Claude przez konektor anki-bridge doda do talii „Z rozmów” 3–5 kart: zawsze 3 zdania „Better” i najwyżej 2 ważne błędy, błąd w jednym słowie jako kartę z luką, wszystkie z nagraniem ElevenLabs. Karty, które już masz, pominie. Bez konektora nie robi pliku: pomija karty i robi resztę. Wersja z zakładki „Dziś” zapisuje też w trackerze użyte słowa, linie „Overused”, wynik i błędy.</p>')
rep("C7f tagi",
    '<b>naturalniej</b> (lepsza wersja Twojego zdania), <b>zwrot</b> (zwrot od AI).</p>',
    '<b>naturalniej</b> (lepsza wersja Twojego zdania), <b>zwrot</b> (zwrot od AI), <b>zamiennik</b> (zamiennik oklepanego słowa), <b>luka</b> (karta z luką).</p>')
rep("C7g import paragraph",
    '''    <p>Import robisz dwa razy w tygodniu, w środę i w piątek, dla wszystkich plików naraz: w Anki na komputerze <b>Plik → Importuj</b> i wybierz plik. Separator, HTML i talia ustawią się same. Potem kliknij <b>Synchronizuj</b>, a karty pojawią się w AnkiWeb i na telefonie. Sam AnkiWeb w przeglądarce nie importuje plików.</p>
''', '')
i, j = cut("C7h slowa do anki", '    <p class="lbl">Słowa do Anki</p>\n', '    <div class="bhead"><span class="eyebrow">Prompt: karty z rozmowy</span>')
html = html[:i] + '''    <p class="lbl">Słowa do Anki</p>
    <p>Od poniedziałku do piątku karta „Anki na dziś” ma prompt ze słowami z dzisiejszej paczki, których nie umiałeś, a w sobotę ze słowami, które wypadły w teście tygodnia. Claude doda je przez konektor jako zdania do talii „Słowa”, z nagraniami, i pominie te, które już masz.</p>
''' + html[j:]
rep("C7i current Karty z rozmowy",
    '<div class="prompt" id="prompt-anki-z">${esc(ankiPrompt())}</div>',
    '<div class="prompt" id="prompt-anki-z">${esc(ankiPrompt([], true))}</div>')
rep("C7j lista slowek",
    'Skopiuj ten prompt, wklej pod nim swoją listę i wyślij. AI zrobi plik .txt do talii „Słowa” w tym samym formacie co przycisk „Plik do Anki”: przód PL, tył EN z przykładem, pole Audio do wymowy. Importujesz go w środę albo w piątek razem z resztą.</p>',
    'Skopiuj ten prompt, wklej pod nim swoją listę i wyślij. Claude przez konektor anki-bridge doda słowa jako zdania do talii „Słowa”, z nagraniami ElevenLabs, i pominie te, które już masz.</p>')

i, j = cut("C7k nagrania", '  html += sec("nagrania", "Nagrania ElevenLabs w Anki (dla chętnych)", `', '  html += sec("gotowiec", "Gotowiec tygodnia i ElevenLabs", `')
html = html[:i] + '''  html += sec("nagrania", "Nagrania ElevenLabs w Anki", `
    <p><b>Nagrania robi Claude przy dodawaniu kart.</b> Każdy prompt, który dodaje karty (słowa, zwroty tygodnia, karty z rozmowy, karty z gotowca, zamienniki z karty), dodaje je przez konektor anki-bridge, a ten od razu nagrywa angielskie zdanie głosem ElevenLabs i wpisuje nagranie do pola <b>Nagranie</b>. Na telefon przychodzi z następną synchronizacją. Na komputerze nic nie uruchamiasz.</p>
    <ul>
      <li><b>Karta bez nagrania</b> czyta pole Audio wbudowanym głosem Anki, jak dawniej.</li>
      <li><b>Jedno dodanie nagrywa najwyżej 10 kart.</b> Resztę prompt każe Claude dograć od razu, aż nic nie zostanie albo wywołanie niczego nie nagra (wtedy Claude poda błędy).</li>
      <li><b>Nowe nagranie konkretnej karty</b> zastępuje tylko wcześniejsze nagranie ElevenLabs (plik <code>el_…</code>). Inna zawartość pola Nagranie zostaje, a Claude zgłosi wtedy błąd.</li>
      <li><b>Gotowiec</b> nagrywasz jak dotąd skryptem <code>nagranie_gotowca.py</code> (sekcja <a href="#z-gotowiec">Gotowiec</a>).</li>
    </ul>`);
''' + html[j:]

i = html.find("const EL_SCRIPT = ")
if i < 0 or html.count("const EL_SCRIPT = ") != 1 or html.count("EL_SCRIPT") != 1:
    sys.exit("C7l EL_SCRIPT: not found once, or still referenced")
html = html[:i] + html[html.index("\n", i) + 1:]

rep("C7m gotowiec two scripts",
    'Dlatego oba skrypty (<code>nagranie_gotowca.py</code> i <code>elevenlabs_anki.py</code>) każde <b>nowe</b> nagranie od razu odtwarzają i czekają na Twoją decyzję.',
    'Dlatego skrypt <code>nagranie_gotowca.py</code> każde <b>nowe</b> nagranie od razu odtwarza i czeka na Twoją decyzję.')
rep("C7n gotowiec enter", 'Dobre: nagranie zostaje (w gotowcu trafia do pliku, w Anki do pola Nagranie).', 'Dobre: nagranie zostaje i trafia do pliku.')
rep("C7o gotowiec z", 'Tekst na karcie i w pliku się nie zmienia.', 'Tekst w pliku się nie zmienia.')
rep("C7p gotowiec o", 'Odrzuć: w gotowcu fragment wypada z nagrania, w Anki karta gra wbudowanym głosem Anki.', 'Odrzuć: fragment wypada z nagrania.')
rep("C7q gotowiec file 3",
    'i 10 kart, 5 z łącznikami i 5 z frazami (<b>tydzien-N-anki.txt</b>, importujesz w środę do talii „Z rozmów”).</li>',
    'i 10 kart, 5 z łącznikami i 5 z frazami: z konektorem anki-bridge Claude dodaje je prosto do talii „Z rozmów”, z nagraniami, zamiast pliku.</li>')
rep("C7r gotowiec folder",
    '<li>Zapisz skrypt z dołu sekcji jako <code>nagranie_gotowca.py</code> w tym samym folderze co <code>elevenlabs_anki.py</code>. Klucz API i głos są te same (<code>ELEVENLABS_API_KEY</code>, <code>ELEVENLABS_VOICE_ID</code>, sekcja <a href="#z-nagrania">Nagrania</a>). Anki nie jest potrzebne.</li>',
    '<li>Zapisz skrypt z dołu sekcji jako <code>nagranie_gotowca.py</code> w swoim folderze. Klucz API i głos bierze ze zmiennych Windows <code>ELEVENLABS_API_KEY</code> i <code>ELEVENLABS_VOICE_ID</code> (ustawionych raz przez <code>setx</code>). Anki nie jest potrzebne.</li>')
rep("C7s bledy sync",
    '<li>dodaje do Anki 3–5 kart (zawsze 3 zdania „Better” i najwyżej 2 ważne błędy) i synchronizuje Anki,</li>',
    '<li>dodaje do Anki 3–5 kart (zawsze 3 zdania „Better” i najwyżej 2 ważne błędy), z nagraniami ElevenLabs,</li>')
rep("C7t bledy file",
    '<p>Komputer wyłączony? Karty dostaniesz w pliku: zaimportuj go w Anki na komputerze, Plik → Importuj, potem <b>Synchronizuj</b>. Tracker zapisuje się i tak, bo nie zależy od komputera.</p>',
    '<p>Komputer może być wyłączony: Claude dodaje karty przez konektor anki-bridge, także z telefonu. Gdy w rozmowie nie ma konektora, Claude pomija karty, bez pliku, a tracker zapisuje i tak.</p>')
rep("C7u bledy drill",
    'Część 1: AI pokazuje zdanie po polsku, Ty od razu mówisz je po angielsku, na głos.',
    'Część 1: AI mówi zdanie po polsku raz, powoli, a Ty od razu mówisz je po angielsku, na głos.')

open(dst, "w", encoding="utf-8").write(html)
print("ok")
