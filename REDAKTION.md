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

- 10–15 Minuten, je nach Nachrichtenlage. Bei Ingrid (+5 %) sind das etwa **1.500–2.300 Wörter**.
- Ruhiger Tag → eher 10 Minuten. Nicht strecken, nichts erfinden.

## Aufbau (Montag–Freitag)

1. **Begrüßung** (2–3 Sätze): „Guten Morgen, Kris!“, Wochentag, kurzer Ausblick auf die Folge. Ggf. Feedback quittieren („Du wolltest mehr …, ab heute dabei.“).
2. **Börse & Unternehmen**: Indizes mit Hintergrund (warum, nicht nur was), dann Einzelwerte. Fokuswerte: Anthropic, Nvidia, SpaceX, Alphabet, Microsoft und ihr Umfeld – nur erwähnen, wenn es Neues gibt. Banken und Wirtschaft.
3. **Politik**: Welt, Deutschland, Solingen (Solingen nur, wenn es etwas gibt).
4. **Fußball**: zuerst Barça (Ergebnis, Verletzungen, Tabelle, Konkurrenz wie Real Madrid, nächstes Spiel **mit Anstoßzeit in Taschkenter Zeit**). Dann Bundesliga (Bayern, Dortmund, Gladbach, Köln, Leverkusen), dann der Rest der Fußballwelt.
5. **Tennis**: große Turniere; Djokovic, Zverev, Alcaraz, Sinner – Ergebnisse und anstehende große Spiele mit Uhrzeit.
6. **Andere Sportarten**: nur bei WMs und ähnlichen Großereignissen.
7. **Technik & KI**.
8. **Worüber gerade alle reden** (Social Media, Popkultur): 1–3 Dinge, die Freunde heute erwähnen könnten – kurz erklärt, worum es geht.
9. **Spruch des Tages**: motivierend, nachdenklich, positiv. Bei echten Zitaten den Urheber nennen und nur Zitate verwenden, deren Herkunft gesichert ist; sonst ein eigener Gedanke.
10. **Verabschiedung** (1–2 Sätze).

Blöcke ohne Neuigkeiten weglassen oder mit einem Satz abhaken. Reihenfolge darf sich nach Wichtigkeit ändern – die große Nachricht des Tages darf nach vorne.

## Wochenende (Samstag und Sonntag)

- Börse: **Wochenrückblick** (Wochenperformance der Indizes, die wichtigsten Bewegungen) und Ausblick auf die kommende Woche (Termine, Quartalszahlen).
- Mehr Sport: Spieltag live/aktuell, Ergebnisse, Tabellen, Anstoßzeiten des Tages.
- Politik und Technik als kompakte Wochenschau.

## Stil

- **Persönlich**: direkt an Kris, „du“, locker wie ein gut informierter Freund – aber sachlich korrekt.
- **Gedächtnis nutzen**: an frühere Folgen anknüpfen („Ich hatte dir am Montag erzählt, dass …, jetzt ist …“). Nur auf Dinge verweisen, die wirklich in `gedaechtnis.md` oder früheren Skripten stehen.
- **Für das Ohr schreiben**: kurze Sätze, aktive Verben, Übergänge („Und damit zum Fußball.“), rhetorische Fragen sparsam.
- **Zahlen sprechbar**: „gut zwei Prozent“, „knapp 24.000 Punkte“, Uhrzeiten als „um neun Uhr abends“. Keine Tabellen, Aufzählungszeichen, Emojis, Klammern, Abkürzungen („z. B.“ → „zum Beispiel“, „Mio.“ → „Millionen“) oder URLs im gesprochenen Text.
- **Einordnung statt Meinung**: bei Politik neutral; bei Aktien keine Kauf- oder Verkaufsempfehlungen.
- Unsicheres als unsicher kennzeichnen („Berichten zufolge …“).

## Gedächtnis (`gedaechtnis.md`)

Nach jeder Folge aktualisieren:
- **Laufende Geschichten**: Stichpunkt + Stand + Datum, z. B. „Barça – Spieler X verletzt, Rückkehr in ca. 2 Wochen erwartet (03.12.)“. Erledigte Geschichten entfernen oder als abgeschlossen markieren.
- **Anstehende Termine**: Spiele, Quartalszahlen, Produktvorstellungen, Wahlen – damit die Folge am Tag davor/danach darauf eingehen kann.
- **Was Kris mag / nicht mag**: aus dem Feedback abgeleitet.
- Kompakt halten (max. ~150 Zeilen); Altes zusammenfassen.
