# Kris' Tages-Podcast

Persönlicher täglicher Audio-Podcast, erstellt mit Claude.

- `episodes/JJJJ-MM-TT.md`: Skript einer Folge (erste Zeile `# Titel`, optional zweite Zeile `Shownotes: …`, danach der gesprochene Text)
- `scripts/build.py`: macht daraus MP3s (edge-tts, Stimme Ingrid, normales Tempo; Zahlen und Namen werden über `scripts/sprechtext.py` und `aussprache.json` sprechbar gemacht) und den Feed
- `.github/workflows/build.yml`: läuft automatisch bei jeder neuen Folge
- Feed: https://kristianradulovic.github.io/tages-podcast/feed.xml

Stimme ändern: in `scripts/build.py` den Wert `VOICE` anpassen, verfügbare Stimmen mit `edge-tts --list-voices` (nicht angebotene Stimmen ersetzt der Dienst stillschweigend).

Aussprache prüfen: Workflow „Aussprache-Test“ (`scripts/aussprache_test.py`, Kandidaten in `pruefung/kandidaten.json`, Bericht in `pruefung/bericht.md`).
