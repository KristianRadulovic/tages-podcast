"""Erzeugt Stimmproben in docs/samples/ zum Vergleichen (läuft in GitHub Actions)."""
import asyncio
from pathlib import Path

import edge_tts

OUT = Path(__file__).resolve().parent.parent / "docs" / "samples"

TEXT = (
    "Guten Morgen! Heute geht's in einer Minute um eine Frage, die du dir vielleicht "
    "noch nie gestellt hast: Warum macht Kaffee eigentlich wach? "
    "Den Tag über sammelt sich in deinem Gehirn ein Stoff namens Adenosin. Je mehr davon andockt, "
    "desto müder wirst du. Koffein sieht Adenosin so ähnlich, dass es einfach dessen Platz besetzt. "
    "Die Müdigkeit ist also noch da, sie kommt nur nicht mehr an. Ziemlich clever, oder?"
)

VARIANTS = [
    ("1-katja-schneller", "de-DE-KatjaNeural", "+20%"),
    ("2-seraphina", "de-DE-SeraphinaMultilingualNeural", "+15%"),
    ("3-amala", "de-DE-AmalaNeural", "+20%"),
    ("4-seraphina-schneller", "de-DE-SeraphinaMultilingualNeural", "+25%"),
]


async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, voice, rate in VARIANTS:
        try:
            await edge_tts.Communicate(TEXT, voice, rate=rate).save(str(OUT / f"{name}.mp3"))
            print("ok", name)
        except Exception as e:  # eine fehlende Stimme soll die anderen nicht blockieren
            print("FEHLER", name, e)


asyncio.run(main())
