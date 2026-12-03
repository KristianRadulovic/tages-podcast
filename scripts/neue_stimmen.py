"""Erkennt neue kostenlose Stimmen, die Deutsch sprechen, und baut eine Hörprobe für den Folgenanfang.

stimmen.json im Repository merkt sich alle bekannten Stimmen. Taucht beim Vertonen einer neuen
Folge eine unbekannte Stimme auf, wird vor die Folge gesetzt:
  1. Ankündigung in der aktuellen Stimme
  2. ein bis zwei Minuten der heutigen Folge in der neuen Stimme
  3. Überleitung zurück zur aktuellen Stimme
Danach gilt die Stimme als bekannt und wird nicht noch einmal angekündigt.
"""
import json
import re
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
BEKANNT = ROOT / "stimmen.json"

LAENDER = {
    "DE": "aus Deutschland", "AT": "aus Österreich", "CH": "aus der Schweiz",
    "US": "aus den USA", "GB": "aus Großbritannien", "AU": "aus Australien",
    "BR": "aus Brasilien", "IT": "aus Italien", "FR": "aus Frankreich",
    "KR": "aus Korea", "ES": "aus Spanien", "IN": "aus Indien",
}


def spricht_deutsch(v: dict) -> bool:
    return v["Locale"].startswith("de-") or "Multilingual" in v["ShortName"]


def beschreibung(v: dict) -> str:
    """'de-DE-SeraphinaMultilingualNeural' -> 'Seraphina, eine mehrsprachige Frauenstimme aus Deutschland'"""
    teil = v["ShortName"].split("-", 2)[-1].replace("Neural", "")
    mehrsprachig = "Multilingual" in teil
    name = teil.replace("Multilingual", "")
    art = "Frauenstimme" if v["Gender"] == "Female" else "Männerstimme"
    land = LAENDER.get(v["Locale"].split("-")[-1], "")
    return f"{name}, eine {'mehrsprachige ' if mehrsprachig else ''}{art} {land}".strip()


async def finde_neue() -> tuple[list[dict], list[str]]:
    """Liefert (neue Stimmen, vollständige aktuelle Liste). Beim allerersten Lauf: keine neuen."""
    alle = [v for v in await edge_tts.list_voices() if spricht_deutsch(v)]
    namen = sorted(v["ShortName"] for v in alle)
    if not BEKANNT.exists():
        BEKANNT.write_text(json.dumps(namen, indent=2), encoding="utf-8")
        return [], namen
    bekannt = set(json.loads(BEKANNT.read_text(encoding="utf-8")))
    return [v for v in alle if v["ShortName"] not in bekannt], namen


def merke(namen: list[str]):
    BEKANNT.write_text(json.dumps(namen, indent=2), encoding="utf-8")


def ausschnitt(text: str, woerter: int) -> str:
    """Die ersten ca. `woerter` Wörter, an einem Satzende abgeschnitten."""
    saetze = re.split(r"(?<=[.!?])\s+", text)
    out, n = [], 0
    for s in saetze:
        out.append(s)
        n += len(s.split())
        if n >= woerter:
            break
    return " ".join(out)


async def hoerprobe(neue: list[dict], text: str, stimme: str, tempo: str, ziel: Path):
    """Schreibt Ankündigung + Hörprobe(n) als MP3 nach `ziel`. Höchstens zwei Stimmen mit Probe."""
    mit_probe = neue[:2]
    # eine neue Stimme: gut zwei Minuten Probe, zwei Stimmen: je gut eine Minute
    woerter = 280 if len(mit_probe) == 1 else 140
    teile = []

    if len(neue) == 1:
        ansage = (f"Kurz vorweg, Kris: Es gibt eine neue kostenlose Stimme, {beschreibung(neue[0])}. "
                  "Damit du direkt vergleichen kannst, hörst du jetzt den Anfang der heutigen Folge mit ihr.")
    else:
        liste = "; ".join(beschreibung(v) for v in neue)
        ansage = (f"Kurz vorweg, Kris: Es gibt {len(neue)} neue kostenlose Stimmen: {liste}. "
                  + ("Du hörst jetzt von den ersten beiden jeweils den Anfang der heutigen Folge."
                     if len(neue) > 2 else "Du hörst jetzt von beiden jeweils den Anfang der heutigen Folge."))
    teile.append((ansage, stimme))

    probe = ausschnitt(text, woerter)
    for i, v in enumerate(mit_probe):
        name = beschreibung(v).split(",")[0]
        if i > 0:
            teile.append((f"Und jetzt dieselbe Stelle mit {name}.", stimme))
        teile.append((probe, v["ShortName"]))

    teile.append(("Das war die Hörprobe. Wenn dir die neue Stimme besser gefällt, schreib es einfach ins "
                  "Feedback-Postfach, dann stelle ich um. Und jetzt die Folge in gewohnter Stimme, von vorne.",
                  stimme))

    with open(ziel, "wb") as f:
        for i, (t, s) in enumerate(teile):
            tmp = ziel.with_suffix(f".teil{i}.mp3")
            await edge_tts.Communicate(t, s, rate=tempo).save(str(tmp))
            f.write(tmp.read_bytes())
            tmp.unlink()
