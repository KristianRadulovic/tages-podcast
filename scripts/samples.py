"""Erzeugt Stimmproben in docs/samples/ zum Vergleichen (läuft in GitHub Actions).

Verfügbare Stimmen: `edge-tts --list-voices`. Achtung: Nicht angebotene Stimmen
ersetzt der Dienst stillschweigend durch die Standardstimme.
"""
import asyncio
import shutil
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

VOICE = "de-AT-IngridNeural"
RATES = ["+0%", "+5%", "+10%", "+15%"]


async def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    for rate in RATES:
        name = f"Ingrid {rate.replace('+', 'plus ').replace('%', ' Prozent')}.mp3"
        await edge_tts.Communicate(TEXT, VOICE, rate=rate).save(str(OUT / name))
        print("ok", name)


asyncio.run(main())
