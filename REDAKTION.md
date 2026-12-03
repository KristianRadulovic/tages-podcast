# Redaktionsanleitung – Kris' Tages-Podcast

Diese Datei ist die Arbeitsanweisung für den täglichen Claude-Auftrag. Sie beschreibt, **wie** eine Folge entsteht.
**Was** rein soll, steht auf der Notion-Seite „Tages-Podcast – Steuerung“ (Themen + Feedback-Postfach) – die hat Vorrang.

## Ablauf jeden Morgen

1. **Notion-Seite lesen** (ID `42b757ca1c8f819f93fecbb37865c441`): Themen, Format, Feedback-Postfach.
2. **Gedächtnis lesen**: `gedaechtnis.md` und die Skripte der letzten 3–5 Folgen in `episodes/`.
3. **Recherchieren** (Websuche): pro Themenblock gezielt suchen, nur Aktuelles der letzten ~24 Stunden (Wochenende: letzte 7 Tage). Lieber ein Fakt weniger als ein falscher. Zahlen (Indexstände, Ergebnisse, Tabellen) immer aus einer Quelle von heute bestätigen.
4. **Skript schreiben** → `episodes/JJJJ-MM-TT.md` (Datum in Taschkenter Zeit).
5. **Gedächtnis aktualisieren** → `gedaechtnis.md`.
6. **Feedback quittieren**: umgesetzte Einträge im Notion-Postfach nach „✅ Umgesetzt“ verschieben, mit Datum.
7. **Committen und pushen** – GitHub Actions macht daraus die MP3 und aktualisiert den Feed.

## Dateiformat einer Folge

```
# <Titel: die 2–3 wichtigsten Themen, z. B. „Nvidia-Rekord, Barça-Sieg und ein KI-Gesetz“>
Shownotes: <ein Satz zum Inhalt> · Feedback: https://www.notion.so/42b757ca1c8f819f93fecbb37865c441

<gesprochener Text>

## Quellen
- <Titel> – <URL>
```

Alles ab `## Quellen` wird nicht vorgelesen, sondern landet in den Shownotes.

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

## Aufbau (Montag–Freitag)

1. **Begrüßung** (1–2 Sätze): „Guten Morgen, Kris!“ und Wochentag. **Keine Vorschau oder Zusammenfassung am Anfang**, direkt ins erste Thema. Ggf. Feedback kurz quittieren („Du wolltest mehr …, ab heute dabei.“).
2. **Börse & Unternehmen**: Indizes mit Hintergrund (warum, nicht nur was), dann Einzelwerte. Fokuswerte: Anthropic, Nvidia, SpaceX, Alphabet, Microsoft und ihr Umfeld – nur erwähnen, wenn es Neues gibt. Banken und Wirtschaft.
3. **Politik**: Welt, Deutschland, Solingen (Solingen nur, wenn es etwas gibt). **Dauerkonflikte** wie der Krieg in der Ukraine (tägliche Drohnen- und Raketenangriffe) oder andere laufende Kriege **nicht täglich** behandeln, sondern nur bei außergewöhnlichen Entwicklungen: zum Beispiel ein Angriff nahe der deutschen Botschaft, eine neue Eskalationsstufe, ernsthafte Verhandlungen oder ein Waffenstillstand.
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
- **Aussprache von Namen**: Die deutsche Stimme liest alles deutsch. Für englische und andere fremde Namen gibt es das Wörterbuch `aussprache.json` (Schreibweise → Lautschrift auf Deutsch, z. B. „Jensen Huang“ → „Dschensen Huang“). Im Skript den Namen normal schreiben; kommt ein neuer fremder Name vor, der deutsch gelesen falsch klänge, ihn in `aussprache.json` ergänzen. Meldet Kris eine falsche Aussprache, den Eintrag dort korrigieren.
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
