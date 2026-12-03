# Kris' Tages-Podcast

Persönlicher täglicher Audio-Podcast, erstellt mit Claude.

- `episodes/JJJJ-MM-TT.md`: Skript einer Folge (erste Zeile `# Titel`, optional zweite Zeile `Shownotes: …`, danach der gesprochene Text)
- `scripts/build.py`: macht daraus MP3s (edge-tts, Stimme Katja) und den Feed
- `.github/workflows/build.yml`: läuft automatisch bei jeder neuen Folge
- Feed: https://kristianradulovic.github.io/tages-podcast/feed.xml

Stimme ändern: in `scripts/build.py` den Wert `VOICE` anpassen, z. B. `de-DE-AmalaNeural`.
