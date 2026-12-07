"""Baut aus den Skripten in episodes/ die MP3-Dateien und den Podcast-Feed.

Jede Folge ist eine Datei episodes/JJJJ-MM-TT.md:

    # Titel der Folge
    Shownotes: kurze Beschreibung (optional, eine Zeile)

    Gesprochener Text ...

Läuft in GitHub Actions (siehe .github/workflows/build.yml).
"""
import asyncio
import html
import os
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path

import hashlib

import edge_tts
from mutagen.mp3 import MP3

from neue_stimmen import finde_neue, folge_mit_hoerprobe, merke
from sprechtext import sprechtext

ROOT = Path(__file__).resolve().parent.parent
EPISODES = ROOT / "episodes"
DOCS = ROOT / "docs"
AUDIO = DOCS / "audio"

BASE_URL = os.environ.get("BASE_URL", "https://kristianradulovic.github.io/tages-podcast")
VOICE = os.environ.get("VOICE", "de-AT-IngridNeural")
RATE = os.environ.get("RATE", "+0%")  # Tempo; Stimmen-Liste: edge-tts --list-voices
TITLE = "Kris' Tages-Podcast"
DESCRIPTION = "Jeden Tag ein paar Minuten zu deinen Lieblingsthemen, erstellt mit Claude."
AUTHOR = "Kris"


def parse(path: Path):
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    title = lines[0].lstrip("# ").strip() if lines and lines[0].startswith("#") else path.stem
    body = lines[1:] if lines and lines[0].startswith("#") else lines
    notes = ""
    if body and body[0].lower().startswith("shownotes:"):
        notes = body[0].split(":", 1)[1].strip()
        body = body[1:]
    text = "\n".join(body).strip()
    # Alles ab "## Quellen" wird nicht vorgelesen, sondern an die Shownotes gehängt
    if "## Quellen" in text:
        text, sources = text.split("## Quellen", 1)
        text = text.strip()
        notes = (notes + "\n\nQuellen:\n" + sources.strip()).strip()
    return title, notes, text


async def synthesize(text: str, target: Path):
    await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(target))


def main():
    AUDIO.mkdir(parents=True, exist_ok=True)
    items = []
    try:
        neue, alle_stimmen = asyncio.run(finde_neue())
    except Exception as e:  # Stimmenabfrage darf die Folge nie blockieren
        print("Stimmenabfrage fehlgeschlagen:", e)
        neue, alle_stimmen = [], None
    episoden = [p for p in sorted(EPISODES.glob("*.md"), reverse=True) if re.match(r"\d{4}-\d{2}-\d{2}", p.stem)]
    for path in episoden:
        title, notes, text = parse(path)
        mp3 = AUDIO / f"{path.stem}.mp3"
        # Nur neu vertonen, wenn die Folge fehlt oder ihr Skript (bzw. Stimme/Tempo) geändert wurde.
        # Änderungen an aussprache.json oder sprechtext.py vertonen alte Folgen bewusst NICHT neu,
        # sonst tauchen sie in Podcast-Apps als neue Folgen auf.
        spoken = sprechtext(text)
        fingerprint = "v2-" + hashlib.sha256(f"{VOICE}|{RATE}|{title}|{text}".encode()).hexdigest()
        stamp = AUDIO / f"{path.stem}.hash"
        alter_stempel = stamp.exists() and not stamp.read_text().strip().startswith("v2-")
        if mp3.exists() and alter_stempel:
            pass  # Folge aus der Zeit vor dieser Regel: so lassen, wie sie ist
        elif not mp3.exists() or not stamp.exists() or stamp.read_text().strip() != fingerprint:
            print(f"Erzeuge Audio für {path.name} ...")
            fertig = False
            # Neue Stimme(n)? Dann liest sie den Anfang der neuesten Folge, danach geht es normal weiter
            if neue and path == episoden[0]:
                try:
                    asyncio.run(folge_mit_hoerprobe(neue, spoken, VOICE, RATE, mp3))
                    (AUDIO / f"{path.stem}.stimmen").write_text(", ".join(v["ShortName"] for v in neue))
                    merke(alle_stimmen)
                    fertig = True
                    print("Folge mit Hörprobe neuer Stimme(n):", [v["ShortName"] for v in neue])
                except Exception as e:
                    print("Hörprobe fehlgeschlagen, Folge ohne Hörprobe:", e)
            if not fertig:
                asyncio.run(synthesize(spoken, mp3))
            stamp.write_text(fingerprint)
        stimmen_info = AUDIO / f"{path.stem}.stimmen"
        if stimmen_info.exists():
            notes = f"Die ersten Minuten liest eine neue Stimme: {stimmen_info.read_text().strip()}\n\n" + notes
        # Eigene Kennung pro Vertonung, damit Podcast-Apps eine neu vertonte Folge nicht mit der alten verwechseln
        version = stamp.read_text().strip().removeprefix("v2-")[:8]
        duration = int(MP3(mp3).info.length)
        date = datetime.strptime(path.stem[:10], "%Y-%m-%d").replace(hour=5, tzinfo=timezone.utc)
        items.append(f"""    <item>
      <title>{html.escape(title)}</title>
      <description>{html.escape(notes or title)}</description>
      <pubDate>{format_datetime(date)}</pubDate>
      <guid isPermaLink="false">{path.stem}-{version}</guid>
      <enclosure url="{BASE_URL}/audio/{mp3.name}?v={version}" length="{mp3.stat().st_size}" type="audio/mpeg"/>
      <itunes:duration>{duration}</itunes:duration>
      <itunes:explicit>false</itunes:explicit>
    </item>""")

    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">
  <channel>
    <title>{html.escape(TITLE)}</title>
    <link>{BASE_URL}/</link>
    <language>de</language>
    <description>{html.escape(DESCRIPTION)}</description>
    <itunes:author>{AUTHOR}</itunes:author>
    <itunes:image href="{BASE_URL}/cover.png"/>
    <itunes:category text="News"/>
    <itunes:explicit>false</itunes:explicit>
    <itunes:block>Yes</itunes:block>
{chr(10).join(items)}
  </channel>
</rss>
"""
    (DOCS / "feed.xml").write_text(feed, encoding="utf-8")
    (DOCS / ".nojekyll").touch()
    print(f"Feed mit {len(items)} Folge(n) geschrieben.")


if __name__ == "__main__":
    main()
