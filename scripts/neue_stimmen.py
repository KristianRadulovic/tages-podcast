"""Erkennt neue kostenlose Stimmen, die Deutsch sprechen, und baut eine Hörprobe für den Folgenanfang.

stimmen.json im Repository merkt sich alle bekannten Stimmen. Taucht beim Vertonen einer neuen
Folge eine unbekannte Stimme auf, wird die Folge so vertont:
  1. kurze Ankündigung in der aktuellen Stimme
  2. die ersten ca. zwei Minuten der Folge in der neuen Stimme
  3. die aktuelle Stimme liest einfach weiter (kein Neustart)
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


def teile_text(text: str, woerter: int) -> tuple[str, str]:
    """Teilt den Text nach ca. `woerter` Wörtern an einem Satzende: (Anfang, Rest)."""
    saetze = re.split(r"(?<=[.!?])\s+", text)
    n = 0
    for i, satz in enumerate(saetze):
        n += len(satz.split())
        if n >= woerter:
            return " ".join(saetze[: i + 1]), " ".join(saetze[i + 1 :])
    return text, ""


async def folge_mit_hoerprobe(neue: list[dict], text: str, stimme: str, tempo: str, ziel: Path):
    """Vertont die ganze Folge: kurze Ansage, dann liest die neue Stimme die ersten ca. zwei Minuten,
    danach liest die gewohnte Stimme ohne Neustart einfach weiter. Höchstens zwei neue Stimmen
    kommen dran (je ca. eine Minute, nacheinander)."""
    mit_probe = neue[:2]
    woerter = 280 if len(mit_probe) == 1 else 140  # ca. zwei Minuten insgesamt
    teile = []

    if len(neue) == 1:
        ansage = (f"Kurz vorweg, Kris: Es gibt eine neue kostenlose Stimme, {beschreibung(neue[0])}. "
                  "Sie liest dir jetzt den Anfang der heutigen Folge vor, danach geht es in gewohnter Stimme weiter. "
                  "Wenn sie dir besser gefällt, schreib es einfach ins Feedback-Postfach.")
    else:
        liste = "; ".join(beschreibung(v) for v in neue)
        ansage = (f"Kurz vorweg, Kris: Es gibt {len(neue)} neue kostenlose Stimmen: {liste}. "
                  f"{'Die ersten beiden lesen' if len(neue) > 2 else 'Beide lesen'} dir nacheinander den Anfang der heutigen Folge vor, "
                  "danach geht es in gewohnter Stimme weiter. Wenn dir eine besser gefällt, schreib es einfach ins Feedback-Postfach.")
    teile.append((ansage, stimme))

    rest = text
    for v in mit_probe:
        abschnitt, rest = teile_text(rest, woerter)
        if abschnitt:
            teile.append((abschnitt, v["ShortName"]))
    if rest:
        teile.append((rest, stimme))

    with open(ziel, "wb") as f:
        for i, (t, s) in enumerate(teile):
            tmp = ziel.with_suffix(f".teil{i}.mp3")
            await edge_tts.Communicate(t, s, rate=tempo).save(str(tmp))
            f.write(tmp.read_bytes())
            tmp.unlink()
