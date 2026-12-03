"""Erzeugt Stimmproben in docs/samples/ zum Vergleichen (läuft in GitHub Actions).

Fragt zuerst ab, welche Stimmen der Dienst wirklich anbietet, und nimmt nur weibliche
Stimmen, die Deutsch sprechen (deutsche und mehrsprachige).
"""
import asyncio
import hashlib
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
RATE = "+20%"


async def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    voices = await edge_tts.list_voices()
    (OUT / "alle-stimmen.txt").write_text(
        "\n".join(sorted(f"{v['ShortName']}\t{v['Gender']}" for v in voices)), encoding="utf-8"
    )
    chosen = [
        v["ShortName"] for v in voices
        if v["Gender"] == "Female"
        and (v["Locale"].startswith("de-") or "Multilingual" in v["ShortName"])
    ]
    print("Kandidaten:", chosen)
    seen = {}
    for name in chosen:
        target = OUT / f"{name}.mp3"
        try:
            await edge_tts.Communicate(TEXT, name, rate=RATE).save(str(target))
        except Exception as e:
            print("FEHLER", name, e)
            continue
        digest = hashlib.md5(target.read_bytes()).hexdigest()
        if digest in seen:  # identisch mit einer anderen Probe -> Stimme wird nicht wirklich angeboten
            print("Duplikat von", seen[digest], "->", name, "entfernt")
            target.unlink()
        else:
            seen[digest] = name
            print("ok", name)


asyncio.run(main())
