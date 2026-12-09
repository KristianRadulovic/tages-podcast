"""Erzeugt Hörproben in docs/samples/ zum Vergleichen (läuft in GitHub Actions bei Änderung dieser Datei).

Aktuell: Aussprache englischer Wörter mit "st" und "sp" am Wortanfang. Die deutsche Stimme liest
"St"/"Sp" am Wortanfang als "Scht"/"Schp" (Wall Schtreet). Die automatische Spracherkennung hört
diesen Unterschied nicht, deshalb hier Proben zum Anhören. Kris wählt die beste Variante.
"""
import asyncio
import shutil
from pathlib import Path

import edge_tts

OUT = Path(__file__).resolve().parent.parent / "docs" / "samples"
VOICE = "de-AT-IngridNeural"

ZAHLEN = ["eins", "zwei", "drei", "vier", "fünf", "sechs"]
WORTE = ["Erstes", "Zweites", "Drittes", "Viertes", "Fünftes", "Sechstes", "Siebtes"]

# Englisches w: Die deutsche Stimme liest "W" wie in "Wasser" (also wie ein v). Fürs englische w
# braucht es ein "U" davor (Feedback 09.12.: "Wall" klang wie das deutsche "Wall").
PROBEN_W = [
    ("An der {} ging es gestern aufwärts.", ["Wall Street", "Uollstriet", "Uohlstriet", "Uahlstriet"]),
    ("Das hat schon {} gesagt.", ["Warren Buffett", "Uorren Baffett", "Uarren Baffett"]),
    ("Notenbankchef {} erklärt die Entscheidung.", ["Kevin Warsh", "Kewin Uorsch", "Kewin Uahrsch"]),
    ("Die neue {} kommt im Herbst.", ["Apple Watch", "Äppel Uotsch", "Äppel Uatsch"]),
]

# (Satz mit {}, [Varianten]) – Reihenfolge = Nummer der Variante
PROBEN = [
    ("An der {} ging es gestern aufwärts.", ["Wall Street", "Woll Striet", "Wollstriet", "Woll Sstriet"]),
    ("Die Aktie von {} stieg um fünf Prozent.", ["SpaceX", "Spejs Ex", "Spejsex", "Sspejs Ex"]),
    ("Bei {} hörst du am liebsten Musik.", ["Spotify", "Spottifai", "Sspottifai", "Ess-pottifai"]),
    ("Auf Instagram gibt es neue {}.", ["Stories", "Storis", "Sstoris", "Sstohries"]),
    ("Die {} waren alle auf dem roten Teppich.", ["Stars", "Sstars", "Stahrs"]),
    ("Im {} gibt es eine neue App.", ["App Store", "Äpp Stor", "Äppstor"]),
]


async def hoerprobe(proben, ziel: Path):
    teile = []
    for i, (satz, varianten) in enumerate(proben):
        teile.append(f"{WORTE[i]} Wort.")
        for j, v in enumerate(varianten):
            teile.append(f"Variante {ZAHLEN[j]}: {satz.format(v)}")
    with open(ziel, "wb") as f:
        for k, t in enumerate(teile):
            tmp = OUT / f"tmp{k}.mp3"
            await edge_tts.Communicate(t, VOICE).save(str(tmp))
            f.write(tmp.read_bytes())
            tmp.unlink()
    print("ok", ziel)


# Kris' Vorschlag (09.12.): "Oull street"
PROBEN_OULL = [
    ("An der {} ging es gestern aufwärts.", ["Oull street", "Oull Street", "Oullstriet", "Oull Striet", "Uollstriet"]),
]


async def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    await hoerprobe(PROBEN, OUT / "aussprache-st-sp.mp3")
    await hoerprobe(PROBEN_W, OUT / "aussprache-w.mp3")
    await hoerprobe(PROBEN_OULL, OUT / "aussprache-oull-street.mp3")
    # Kris' Wunsch (09.12.): nur "Uoll Street", einzeln und im Satz
    with open(OUT / "aussprache-uoll-street.mp3", "wb") as f:
        for k, t in enumerate(["Uoll Street.", "An der Uoll Street ging es gestern aufwärts."]):
            tmp = OUT / f"tmp{k}.mp3"
            await edge_tts.Communicate(t, VOICE).save(str(tmp))
            f.write(tmp.read_bytes())
            tmp.unlink()


asyncio.run(main())
