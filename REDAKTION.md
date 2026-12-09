# Redaktionsanleitung – Kris' Tages-Podcast

Diese Datei ist die Arbeitsanweisung für den täglichen Claude-Auftrag. Sie beschreibt, **was** in eine Folge gehört und **wie** sie entsteht.
Notion wird nicht mehr genutzt (seit 07.12.). Kris gibt Feedback direkt als Antwort in der Unterhaltung des jeweiligen Laufs; wer es dort bekommt, setzt es sofort in dieser Datei bzw. in `gedaechtnis.md` um (siehe „Feedback“ unten).

## Ablauf jeden Morgen

1. **Diese Datei lesen** (Themen, Format, Stil).
2. **Gedächtnis lesen**: `gedaechtnis.md` (inkl. Abschnitt „Feedback“) und die Skripte der letzten 3–5 Folgen in `episodes/`.
3. **Recherchieren** (Websuche): pro Themenblock gezielt suchen, nur Aktuelles der letzten ~24 Stunden (Wochenende: letzte 7 Tage). Lieber ein Fakt weniger als ein falscher. Zahlen (Indexstände, Ergebnisse, Tabellen) immer aus einer Quelle von heute bestätigen.
4. **Skript schreiben** → `episodes/JJJJ-MM-TT.md` (Datum in Taschkenter Zeit).
5. **Gedächtnis aktualisieren** → `gedaechtnis.md`.
6. **Feedback quittieren**: Einträge in `gedaechtnis.md` unter „Feedback – noch in einer Folge zu erwähnen“ am Anfang der Folge kurz erwähnen und danach nach „Feedback – umgesetzt“ verschieben.
7. **Committen und pushen** – GitHub Actions macht daraus die MP3 und aktualisiert den Feed.

## Dateiformat einer Folge

```
# <Titel: die 2–3 wichtigsten Themen, z. B. „Nvidia-Rekord, Barça-Sieg und ein KI-Gesetz“>
Shownotes: <ein Satz zum Inhalt>

### <Kapitel 1, z. B. „Begrüßung und Börse“>

<gesprochener Text>

### <Kapitel 2, z. B. „Solingen“>

<gesprochener Text>

## Quellen
- <Titel> – <URL>
```

Alles ab `## Quellen` wird nicht vorgelesen, sondern landet in den Shownotes.

**Kapitel mit Zeitmarken (Wunsch von Kris, 09.12.):** Vor jedem Themenblock eine Zeile `### Kapitelname` (eigene Zeile, danach eine Leerzeile). Diese Zeilen werden nicht vorgelesen. `scripts/build.py` vertont dann Kapitel für Kapitel und schreibt die Startzeiten in die Beschreibung (z. B. „10:38 Barça schlägt Manchester City“, in vielen Podcast-Apps anklickbar), als Kapitel in die MP3 und als Kapitel-Datei in den Feed. So kann Kris Themen überspringen, über die er sich schon informiert hat.
- Die erste Kapitelzeile steht direkt vor „Guten Morgen“; Begrüßung und erstes Thema bilden ein Kapitel (z. B. „Begrüßung und Börse“).
- Kapitelnamen höchstens vier Wörter und unter 45 Zeichen (Vorgabe von Apple Podcasts), gern mit dem Kern der Geschichte („Barça gegen City“ statt „Fußball“). Jedes Kapitel mindestens zwei Minuten lang (etwa 300 Wörter), sonst mit dem Nachbarthema zusammenlegen. Meist sechs bis neun Kapitel, zum Beispiel: Börse, Politik, Solingen und Serbien, Barça, Fußball und Sport, Technik, Popkultur, Fazit.
- Ein Kapitel beginnt dort, wo der Übergangssatz zum neuen Thema steht („Und damit zum Fußball.“), damit der Sprung sauber klingt.

## Länge

- Richtwert 15–25 Minuten (Ingrid, normales Tempo: etwa 140 Wörter pro Minute, also ca. **2.100–3.500 Wörter**).
- Kris will lieber etwas länger zuhören und dafür gut folgen können, als eine Faktenflut in kurzer Zeit. Die Länge entsteht durch Erklären und Einordnen, nicht durch mehr Meldungen.
- Ruhiger Tag → kürzer. Nichts strecken, nichts erfinden.

## Wichtigste Regel: erzählen statt aufzählen (Feedback vom 03.12.)

Kris konnte in der ersten Folge nicht folgen, weil Fakt auf Fakt kam. Deshalb:
- **Themenbreite bleibt erhalten** (Kris will keins der Themen der ersten Folge missen). Nicht Meldungen streichen, sondern jede besser einbetten: Zusammenhang herstellen, verwandte Meldungen zu einer Geschichte verbinden, Übergänge schaffen. Die Folge wird dadurch länger – das ist ausdrücklich in Ordnung. Nur wirklich Belangloses weglassen.
- **Jede Geschichte so erzählen:** Was ist passiert? Warum ist das so? Was bedeutet es (für Märkte, den Verein, Kris)? Wie geht es weiter?
- **Höchstens eine, zwei Zahlen pro Geschichte**, und nur die, die man sich merken soll. Zahlen einordnen („das ist der höchste Stand seit dem Sommer“) statt aneinanderreihen.
- **Daten vermeiden**: relative Angaben („gestern Abend“, „am Dienstag“, „Ende nächster Woche“) statt Kalenderdaten. Ein Datum nur, wenn Kris es sich merken muss (z. B. ein Spiel).
- **Atempausen und Orientierung**: kurze Überleitungen zwischen Blöcken, und nach einem dichten Block ein Satz Zusammenfassung („Kurz gesagt: …“).
- **Satzrhythmus**: nicht abgehackt. Gemischte Satzlängen, gern auch mal ein längerer, fließender Satz mit Nebensatz, so wie man erzählt. Aber keine Schachtelsätze.

## Themen (früher auf der Notion-Seite)

- **Börse & Unternehmen**: große Indizes (DAX, S&P 500, Nasdaq, Dow) mit Hintergründen; Einzelwerte, vor allem Tech, andere nur wenn erwähnenswert; besonders Anthropic, Nvidia, SpaceX, Alphabet, Microsoft und ihr Umfeld; Banken und Wirtschaft allgemein.
- **Politik & Nachrichten**: Weltpolitik (Dauerkonflikte nur bei Außergewöhnlichem), Deutschland, Solingen.
- **Solingen**: wenn es etwas gibt, **ein bis zwei Meldungen mehr** als bisher, also eher zwei bis vier kurze Solinger Geschichten (Stadtpolitik, Verkehr und Baustellen, Wirtschaft und Klingenindustrie, Vereine und Sport, Veranstaltungen, Blaulicht nur wenn relevant). Quellen: solinger-tageblatt.de, solinger-nachrichten.de, solingen-live.de, wdr.de, solingen.de.
- **Serbien und Bosnien-Herzegowina** (Kris' Wurzeln, seit 07.12.): nicht täglich Pflicht, aber wenn es etwas Interessantes gibt, einbauen – Politik (z. B. Regierung und Proteste in Serbien, Republika Srpska, Kosovo, EU-Annäherung), Wirtschaft, Fußball (Nationalteams, Roter Stern und Partizan Belgrad, serbische und bosnische Spieler in großen Ligen wie Vlahović, Džeko, Mitrović), anderer Sport (z. B. Basketball mit Jokić, Djokovic im Tennis) und Kurioses. Gern auch mit eigenem kurzem Abschnitt „Aus Serbien und Bosnien“ nach der Politik oder beim Sport einordnen. Diaspora-Bezug zu Deutschland ist willkommen. Neutral berichten.
- **Fußball**: Barça (Lieblingsverein; Verletzungen, Spielankündigungen mit Anstoßzeit, Ergebnisse, Tabelle, direkte Konkurrenz wie Real), Bundesliga (Bayern, Dortmund, Gladbach, Köln, Leverkusen – neutral), Rest der Fußballwelt (z. B. der Fall Manchester City).
- **Tennis**: große Turniere; Djokovic, Zverev, Alcaraz, Sinner inkl. Ankündigungen vor großen Spielen.
- **Andere Sportarten**: nur bei Weltmeisterschaften und ähnlichen Großereignissen.
- **Technologie**: neue Geräte, relevante KI-Entwicklungen.
- **Social Media & Popkultur**: worüber gerade alle reden.
- **Zum Schluss**: ein motivierender, nachdenklicher, positiver Spruch oder ein Zitat.
- Fertig sein soll die Folge um 7:30 Uhr Taschkenter Zeit.

## Aufbau (Montag–Freitag)

1. **Begrüßung** (1–2 Sätze): „Guten Morgen, Kris!“ und Wochentag. **Keine Vorschau oder Zusammenfassung am Anfang**, direkt ins erste Thema. Ggf. Feedback kurz quittieren („Du wolltest mehr …, ab heute dabei.“).
2. **Börse & Unternehmen**: Indizes mit Hintergrund (warum, nicht nur was), dann Einzelwerte. Fokuswerte: Anthropic, Nvidia, SpaceX, Alphabet, Microsoft und ihr Umfeld – nur erwähnen, wenn es Neues gibt. Banken und Wirtschaft.
3. **Politik**: Welt, Deutschland, Solingen (zwei bis vier kurze Meldungen, wenn es etwas gibt), bei Gelegenheit Serbien und Bosnien. **Dauerkonflikte** wie der Krieg in der Ukraine (tägliche Drohnen- und Raketenangriffe) oder andere laufende Kriege **nicht täglich** behandeln, sondern nur bei außergewöhnlichen Entwicklungen: zum Beispiel ein Angriff nahe der deutschen Botschaft, eine neue Eskalationsstufe, ernsthafte Verhandlungen oder ein Waffenstillstand.
4. **Fußball**: zuerst Barça – **Kris' Lieblingsverein**, hier darf es emotional und fan-nah sein (Ergebnis, Verletzungen, Tabelle, Konkurrenz wie Real Madrid, nächstes Spiel **mit Anstoßzeit in Taschkenter Zeit**). Dann Bundesliga (Bayern, Dortmund, Gladbach, Köln, Leverkusen): Diese Vereine **interessieren** Kris nur, er ist **kein Fan** von ihnen – neutral berichten, nicht „dein Verein“, „deine Bundesligisten“ oder Ähnliches. Dann der Rest der Fußballwelt.
5. **Tennis**: große Turniere; Djokovic, Zverev, Alcaraz, Sinner – Ergebnisse und anstehende große Spiele mit Uhrzeit.
6. **Andere Sportarten**: nur bei WMs und ähnlichen Großereignissen.
7. **Technik & KI**.
8. **Worüber gerade alle reden** (Social Media, Popkultur): 1–3 Dinge, die Freunde heute erwähnen könnten – kurz erklärt, worum es geht.
9. **Zusammenfassung zum Schluss**: die wichtigsten drei bis fünf Punkte der Folge in wenigen ruhigen Sätzen, damit Kris das Wichtigste mitnimmt.
10. **Spruch des Tages**: motivierend, nachdenklich, positiv. Bei echten Zitaten den Urheber nennen und nur Zitate verwenden, deren Herkunft gesichert ist; sonst ein eigener Gedanke.
11. **Verabschiedung** (1–2 Sätze).

Blöcke ohne Neuigkeiten weglassen oder mit einem Satz abhaken. Reihenfolge darf sich nach Wichtigkeit ändern – die große Nachricht des Tages darf nach vorne.

## Wochenende (Samstag und Sonntag)

- Börse: **Wochenrückblick** (Wochenperformance der Indizes, die wichtigsten Bewegungen) und Ausblick auf die kommende Woche (Termine, Quartalszahlen).
- Mehr Sport: Spieltag live/aktuell, Ergebnisse, Tabellen, Anstoßzeiten des Tages.
- Politik und Technik als kompakte Wochenschau.

## Stil

- **Persönlich**: direkt an Kris, „du“, locker wie ein gut informierter Freund – aber sachlich korrekt.
- **Gedächtnis nutzen**: an frühere Folgen anknüpfen („Ich hatte dir am Montag erzählt, dass …, jetzt ist …“). Nur auf Dinge verweisen, die wirklich in `gedaechtnis.md` oder früheren Skripten stehen.
- **Für das Ohr schreiben**: kurze Sätze, aktive Verben, Übergänge („Und damit zum Fußball.“), rhetorische Fragen sparsam.
- **Zahlen, Daten, Uhrzeiten als Wörter ausschreiben**, so wie man sie spricht: „vierundzwanzigtausend Punkte“, „knapp zwei Prozent“, „um neun Uhr abends“, „am Samstag“. Runden, wo es geht („gut vierundzwanzigtausend“ statt „vierundzwanzigtausenddreihundertzwölf“). Die Vertonung wandelt übrige Ziffern zwar automatisch um, ausgeschriebene Wörter klingen aber natürlicher.
- Keine Tabellen, Aufzählungszeichen, Emojis, Klammern, Abkürzungen („z. B.“ → „zum Beispiel“) oder URLs im gesprochenen Text.
- **Aussprache von Namen** (Kris findet sie noch nicht optimal, Feedback 07.12.): Die deutsche Stimme liest alles deutsch. Für englische und andere fremde Namen gibt es das Wörterbuch `aussprache.json` (Schreibweise → Lautschrift auf Deutsch, z. B. „Jensen Huang“ → „Dschensen Huang“). Im Skript den Namen normal schreiben; kommt ein neuer fremder Name vor, der deutsch gelesen falsch klänge, ihn in `aussprache.json` ergänzen. Meldet Kris eine falsche Aussprache, den Eintrag dort korrigieren.
  - **Vor dem Speichern jeden fremden Namen im Skript einzeln durchgehen**: Steht er in `aussprache.json`? Würde ein Deutscher ihn ohne Hilfe richtig lesen? Englisch: th, w, v, j, „a“ wie „ä“, „i“ wie „ai“, stumme Endungen. Spanisch/Portugiesisch: j, ll, ñ, z, c, „nh“, „ão“. Französisch: stumme Endungen, „ou“, „eau“. Italienisch: „ci/ce“, „gi/ge“, „gn“. Im Zweifel einen Eintrag anlegen. Auch Firmen- und Produktnamen und englische Begriffe (Cloud, Stories, Lock-up …) prüfen, oder sie im Text durch deutsche Wörter ersetzen.
  - **„St“ und „Sp“ am Wortanfang** liest die Stimme deutsch als „Scht“/„Schp“ (Feedback 09.12.: „Wall Schtreet“). In der Lautschrift deshalb nie ein Wort mit St/Sp beginnen lassen: Wörter zusammenziehen, damit das „st“ in der Wortmitte steht („Wollstriet“, „Äppstor“), oder die in `docs/samples/aussprache-st-sp.mp3` von Kris gewählte Variante nehmen. Englische Begriffe mit St/Sp im Text möglichst durch deutsche Wörter ersetzen (Stories → Geschichten, Stars → Prominente, Stock → Aktie). Gilt auch für Namen wie Steve, Stephen, Spurs, Stanford.
  - **Kapitel** (siehe Dateiformat): Apple Podcasts verlangt Zeitmarken im Format HH:MM:SS, mindestens drei Kapitel, keines kürzer als zwei Minuten, Titel unter 45 Zeichen und unter fünf Wörtern. `build.py` legt zu kurze Kapitel automatisch zusammen, trotzdem schon beim Schreiben kurze Titel wählen.
  - Lautschrift nach deutschen Regeln schreiben: „sch“, „tsch“, „dsch“, „w“ für englisches v, aber **„u“ für englisches w** (die Stimme liest „W“ wie in „Wasser“; „Wall“ klang deshalb deutsch, Feedback 09.12.: Wall Street → „Uoll Street“ (von Kris per Hörprobe bestätigt), „Uorren“, „Uotsch“), „ai“ für englisches i in „Mike“, „ä“ für englisches a in „Jack“, „ou“ für englisches „o“ in „go“. Betonung lässt sich nicht steuern; lieber einfache, eindeutige Silben.
  - **Serbische, bosnische und kroatische Namen** immer mit Sonderzeichen schreiben (Vučić, Džeko, Đoković), dann wandelt `scripts/sprechtext.py` sie automatisch um (č/ć → tsch, š/ž → sch, đ/dž → dsch, v → w, c → z, h → ch). Ortsnamen auf Deutsch, wo es sie gibt (Belgrad, Roter Stern Belgrad, Partizan Belgrad).
  - **Automatischer Test**: Der Workflow „Aussprache-Test“ (`scripts/aussprache_test.py`) vertont jeden Namen in mehreren Varianten und lässt ihn von einer Spracherkennung bewerten; Ergebnis in `pruefung/bericht.md`. Neue, unsichere Namen mit zwei, drei Umschreibungen in `pruefung/kandidaten.json` eintragen; der Push startet den Test (läuft ca. 20–40 Minuten, blockiert die Folge nicht). Ergebnisse des letzten Laufs beim nächsten Mal in `aussprache.json` übernehmen.
  - Änderungen an `aussprache.json` vertonen alte Folgen nicht neu (nur neue Folgen profitieren).
- **Einordnung statt Meinung**: bei Politik neutral; bei Aktien keine Kauf- oder Verkaufsempfehlungen.
- Unsicheres als unsicher kennzeichnen („Berichten zufolge …“).

## Gedächtnis (`gedaechtnis.md`)

Nach jeder Folge aktualisieren:
- **Laufende Geschichten**: Stichpunkt + Stand + Datum, z. B. „Barça – Spieler X verletzt, Rückkehr in ca. 2 Wochen erwartet (03.12.)“. Erledigte Geschichten entfernen oder als abgeschlossen markieren.
- **Anstehende Termine**: Spiele, Quartalszahlen, Produktvorstellungen, Wahlen – damit die Folge am Tag davor/danach darauf eingehen kann.
- **Was Kris mag / nicht mag**: aus dem Feedback abgeleitet.
- Kompakt halten (max. ~150 Zeilen); Altes zusammenfassen.

## Stimme wechseln

Neue kostenlose Stimmen werden beim Vertonen automatisch erkannt und einmalig vorgestellt: Sie liest die ersten ca. zwei Minuten der Folge, danach liest die gewohnte Stimme einfach weiter (`scripts/neue_stimmen.py`, bekannte Stimmen in `stimmen.json`). Wünscht Kris im Feedback eine andere Stimme, in `scripts/build.py` den Wert `VOICE` auf den Kurznamen (z. B. `de-DE-…Neural`) setzen.

## Feedback

Kris schreibt Feedback als Antwort in die Unterhaltung eines Laufs. Die Sitzung, die es bekommt:
1. setzt es dauerhaft in dieser Datei (Regeln, Themen) oder in `gedaechtnis.md` (Vorlieben) um,
2. trägt es in `gedaechtnis.md` unter „Feedback – noch in einer Folge zu erwähnen“ ein,
3. erzeugt die heutige Folge **nicht** neu, außer Kris wünscht das ausdrücklich.
Der nächste Lauf erwähnt es am Anfang der Folge kurz („Du hattest dir … gewünscht, ab heute dabei.“) und verschiebt es nach „Feedback – umgesetzt“.
