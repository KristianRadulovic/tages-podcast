"""Baut aus den Skripten in episodes/ die MP3-Dateien und den Podcast-Feed.

Jede Folge ist eine Datei episodes/JJJJ-MM-TT.md:

    # Titel der Folge
    Shownotes: kurze Beschreibung (optional, eine Zeile)

    ### Kapitelname (optional, wird nicht vorgelesen)
    Gesprochener Text ...

Zeilen mit "### " markieren Kapitel. Daraus entstehen Zeitmarken in der Beschreibung
(z. B. "03:12 Börse", in vielen Podcast-Apps anklickbar), Kapitel in der MP3 (ID3) und
eine Kapitel-Datei nach dem Podcasting-2.0-Standard.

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
import json
import tempfile

import edge_tts
from mutagen.id3 import CHAP, CTOC, ID3, TIT2, CTOCFlags, ID3NoHeaderError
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


KAPITEL = re.compile(r"^###[ \t]*(.*?)[ \t]*\n+", re.M)


def ohne_kapitel(text: str) -> str:
    """Text ohne Kapitelzeilen. Bleibt für alte Skripte unverändert, damit nachträglich
    eingefügte Kapitel keine Neuvertonung auslösen."""
    return KAPITEL.sub("", text).strip()


def kapitel_teile(text: str) -> list[tuple[str, str]]:
    """[(Kapitelname, Text), ...]; Text vor dem ersten Kapitel gehört zu einem Kapitel 'Begrüßung'."""
    teile, pos, name = [], 0, "Begrüßung"
    for m in KAPITEL.finditer(text):
        vorher = text[pos:m.start()].strip()
        if vorher:
            teile.append((name, vorher))
        name, pos = m.group(1), m.end()
    rest = text[pos:].strip()
    if rest:
        teile.append((name, rest))
    return teile


def zeit(sek: float) -> str:
    """Immer HH:MM:SS, so verlangt es Apple Podcasts für Kapitel in der Beschreibung."""
    sek = int(sek)
    return f"{sek // 3600:02d}:{sek % 3600 // 60:02d}:{sek % 60:02d}"


MIN_KAPITEL = 120  # Apple Podcasts: kein Kapitel kürzer als zwei Minuten
MAX_TITEL = 45     # Apple Podcasts: Titel unter 45 Zeichen, weniger als fünf Wörter


def zusammenfassen(marken: list[dict], gesamt: float) -> list[dict]:
    """Hängt zu kurze Kapitel an das vorherige an (das erste an das nächste), damit Apple die
    Kapitel annimmt. Titel werden verbunden, solange sie kurz genug bleiben."""
    def laenge(ms, i):
        return (ms[i + 1]["startTime"] if i + 1 < len(ms) else gesamt) - ms[i]["startTime"]

    def verbinde(a, b):
        t = f"{a}, {b}" if "und" in a or "," in a else f"{a} und {b}"
        return t if len(t) < MAX_TITEL and len(t.split()) < 5 else a

    ms = [dict(m) for m in marken]
    while len(ms) > 1:
        kurz = [i for i in range(len(ms)) if laenge(ms, i) < MIN_KAPITEL]
        if not kurz:
            break
        i = kurz[0]
        if i == 0:
            ms[1] = {"startTime": 0.0, "title": verbinde(ms[0]["title"], ms[1]["title"])}
            del ms[0]
        else:
            ms[i - 1]["title"] = verbinde(ms[i - 1]["title"], ms[i]["title"])
            del ms[i]
    for m in ms:
        if len(m["title"]) >= MAX_TITEL:
            m["title"] = m["title"][:MAX_TITEL - 2].rsplit(" ", 1)[0]
    return ms


async def vertone_kapitel(teile: list[tuple[str, str]], target: Path) -> list[dict]:
    """Vertont Kapitel für Kapitel, hängt die Teile aneinander und liefert die Startzeiten."""
    marken, start = [], 0.0
    with tempfile.TemporaryDirectory() as tmp, open(target, "wb") as out:
        for i, (name, t) in enumerate(teile):
            teil = Path(tmp) / f"{i}.mp3"
            await synthesize(sprechtext(t), teil)
            marken.append({"startTime": round(start, 1), "title": name})
            start += MP3(teil).info.length
            out.write(teil.read_bytes())
    return marken


async def miss_kapitel(teile: list[tuple[str, str]], gesamt: float) -> list[dict]:
    """Für schon vertonte Folgen: Kapitellängen einzeln messen und auf die echte Länge skalieren."""
    laengen = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, (_, t) in enumerate(teile):
            teil = Path(tmp) / f"{i}.mp3"
            await synthesize(sprechtext(t), teil)
            laengen.append(MP3(teil).info.length)
    faktor = gesamt / sum(laengen) if sum(laengen) else 1
    marken, start = [], 0.0
    for (name, _), laenge in zip(teile, laengen):
        marken.append({"startTime": round(start, 1), "title": name})
        start += laenge * faktor
    return marken


def kapitel_in_mp3(mp3: Path, marken: list[dict]):
    """Schreibt die Kapitel als ID3-Kapitel (CHAP/CTOC) in die MP3, z. B. für Apple Podcasts und Overcast."""
    try:
        tags = ID3(mp3)
    except ID3NoHeaderError:
        tags = ID3()
    tags.delall("CHAP")
    tags.delall("CTOC")
    ende = int(MP3(mp3).info.length * 1000)
    ids = [f"ch{i}" for i in range(len(marken))]
    tags.add(CTOC(element_id="toc", flags=CTOCFlags.TOP_LEVEL | CTOCFlags.ORDERED, child_element_ids=ids,
                  sub_frames=[TIT2(text=["Kapitel"])]))
    for i, k in enumerate(marken):
        bis = int(marken[i + 1]["startTime"] * 1000) if i + 1 < len(marken) else ende
        tags.add(CHAP(element_id=ids[i], start_time=int(k["startTime"] * 1000), end_time=bis,
                      sub_frames=[TIT2(text=[k["title"]])]))
    tags.save(mp3, v2_version=3)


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
        teile = kapitel_teile(text)
        text = ohne_kapitel(text)
        spoken = sprechtext(text)
        fingerprint = "v2-" + hashlib.sha256(f"{VOICE}|{RATE}|{title}|{text}".encode()).hexdigest()
        kapitel_datei = AUDIO / f"{path.stem}.chapters.json"
        marken = None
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
            if not fertig and len(teile) > 1:
                try:
                    marken = asyncio.run(vertone_kapitel(teile, mp3))
                    fertig = True
                except Exception as e:
                    print("Vertonung nach Kapiteln fehlgeschlagen, vertone am Stück:", e)
            if not fertig:
                asyncio.run(synthesize(spoken, mp3))
            stamp.write_text(fingerprint)
            if kapitel_datei.exists():
                kapitel_datei.unlink()
        # Kapitel: bei neuer Vertonung exakt, sonst (alte Folge, nachträglich eingefügte Kapitel) gemessen
        if len(teile) > 1:
            gespeichert = json.loads(kapitel_datei.read_text(encoding="utf-8")) if kapitel_datei.exists() else {}
            schluessel = "k2-" + hashlib.sha256(json.dumps(teile, ensure_ascii=False).encode()).hexdigest()[:12]
            if marken is None and gespeichert.get("schluessel") == schluessel:
                marken = gespeichert["chapters"]
            elif marken is None and not (AUDIO / f"{path.stem}.stimmen").exists():
                try:
                    print(f"Miss Kapitel für {path.name} ...")
                    marken = asyncio.run(miss_kapitel(teile, MP3(mp3).info.length))
                except Exception as e:
                    print("Kapitel konnten nicht gemessen werden:", e)
            if marken and gespeichert.get("schluessel") != schluessel:
                marken = zusammenfassen(marken, MP3(mp3).info.length)
                try:
                    kapitel_in_mp3(mp3, marken)
                except Exception as e:
                    print("ID3-Kapitel fehlgeschlagen:", e)
                kapitel_datei.write_text(json.dumps({"version": "1.2.0", "schluessel": schluessel, "chapters": marken},
                                                    ensure_ascii=False, indent=2), encoding="utf-8")
        elif kapitel_datei.exists():
            kapitel_datei.unlink()
        stimmen_info = AUDIO / f"{path.stem}.stimmen"
        if stimmen_info.exists():
            notes = f"Die ersten Minuten liest eine neue Stimme: {stimmen_info.read_text().strip()}\n\n" + notes
        # Eigene Kennung pro Vertonung, damit Podcast-Apps eine neu vertonte Folge nicht mit der alten verwechseln
        version = stamp.read_text().strip().removeprefix("v2-")[:8]
        kapitel_text = ""
        if marken:
            kapitel_text = "Kapitel:\n" + "\n".join(f"{zeit(k['startTime'])} {k['title']}" for k in marken)
            if "\n\nQuellen:\n" in notes:
                kopf, quellen = notes.split("\n\nQuellen:\n", 1)
                notes = f"{kopf}\n\n{kapitel_text}\n\nQuellen:\n{quellen}"
            else:
                notes = f"{notes}\n\n{kapitel_text}".strip()
        html_notes = "".join(f"<p>{html.escape(absatz).replace(chr(10), '<br>')}</p>" for absatz in (notes or title).split("\n\n"))
        kapitel_tag = (f'\n      <podcast:chapters url="{BASE_URL}/audio/{kapitel_datei.name}?v={version}" type="application/json+chapters"/>'
                       if marken else "")
        duration = int(MP3(mp3).info.length)
        date = datetime.strptime(path.stem[:10], "%Y-%m-%d").replace(hour=5, tzinfo=timezone.utc)
        items.append(f"""    <item>
      <title>{html.escape(title)}</title>
      <description>{html.escape(notes or title)}</description>
      <content:encoded><![CDATA[{html_notes}]]></content:encoded>
      <pubDate>{format_datetime(date)}</pubDate>
      <guid isPermaLink="false">{path.stem}-{version}</guid>
      <enclosure url="{BASE_URL}/audio/{mp3.name}?v={version}" length="{mp3.stat().st_size}" type="audio/mpeg"/>
      <itunes:duration>{duration}</itunes:duration>
      <itunes:explicit>false</itunes:explicit>{kapitel_tag}
    </item>""")

    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:podcast="https://podcastindex.org/namespace/1.0">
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
