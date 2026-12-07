"""Prüft die Aussprache von Namen automatisch (läuft in GitHub Actions, Workflow „Aussprache-Test“).

Für jeden Namen wird ein kurzer Satz mit der Podcast-Stimme vertont, und zwar
- so, wie der Name im Skript steht (ohne Wörterbuch),
- so, wie aussprache.json ihn umschreibt,
- und in jeder Variante aus pruefung/kandidaten.json.

Dann hört ein Spracherkennungsmodell (Whisper) zu:
- Transkript: Was versteht das Modell? Wird der Name erkannt, klingt er zumindest erkennbar.
- Punktzahl: Wie wahrscheinlich hält das Modell die *richtige* Schreibweise des Namens bei diesem
  Audio (mittlere Log-Wahrscheinlichkeit pro Token, näher an 0 ist besser). Damit lassen sich
  mehrere Umschreibungen desselben Namens vergleichen.

Ergebnis: pruefung/bericht.md. Mit der Umgebungsvariable NUR="Name1;Name2" lässt sich die
Prüfung auf einzelne Namen beschränken.
"""
import asyncio
import json
import os
import re
import sys
import tempfile
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

import edge_tts
import torch
import whisper

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sprechtext import suedslawisch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VOICE = os.environ.get("VOICE", "de-AT-IngridNeural")
MODELL = os.environ.get("WHISPER_MODELL", "small")
SATZ = "Heute geht es um {}."
OUT = ROOT / "pruefung"


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in s if not unicodedata.combining(c))).strip()


async def vertonen(text: str, ziel: Path):
    await edge_tts.Communicate(text, VOICE).save(str(ziel))


def punktzahl(model, tok, audio_path: Path, name: str):
    audio = whisper.pad_or_trim(whisper.load_audio(str(audio_path)))
    mel = whisper.log_mel_spectrogram(audio, model.dims.n_mels).to(model.device)
    with torch.no_grad():
        feat = model.embed_audio(mel[None])
        prefix = list(tok.sot_sequence_including_notimestamps)
        vorne = tok.encode(" Heute geht es um")
        ziel = tok.encode(" " + name)
        hinten = tok.encode(".")
        tokens = torch.tensor([prefix + vorne + ziel + hinten], device=model.device)
        logp = model.logits(tokens, feat).log_softmax(-1)[0]
        start = len(prefix) + len(vorne)
        werte = [logp[start + i - 1, t].item() for i, t in enumerate(ziel)]
        transkript = whisper.decode(model, mel, whisper.DecodingOptions(language="de", fp16=False, without_timestamps=True)).text
    return sum(werte) / len(werte), transkript


def main():
    lexikon = json.loads((ROOT / "aussprache.json").read_text(encoding="utf-8"))
    kand_datei = OUT / "kandidaten.json"
    kandidaten = json.loads(kand_datei.read_text(encoding="utf-8")) if kand_datei.exists() else {}
    namen = list(dict.fromkeys(list(lexikon) + list(kandidaten)))
    nur = [n.strip() for n in os.environ.get("NUR", "").split(";") if n.strip()]
    if nur:
        namen = [n for n in namen if n in nur] + [n for n in nur if n not in namen]

    model = whisper.load_model(MODELL)
    tok = whisper.tokenizer.get_tokenizer(model.is_multilingual, num_languages=model.num_languages, language="de", task="transcribe")
    tmp = Path(tempfile.mkdtemp())
    zeilen, ergebnisse = [], {}
    for name in namen:
        varianten = {"wie geschrieben": suedslawisch(name)}
        if name in lexikon:
            varianten["Wörterbuch"] = lexikon[name]
        for i, k in enumerate(kandidaten.get(name, []), 1):
            varianten[f"Kandidat {i}"] = k
        res = []
        for art, sprech in varianten.items():
            f = tmp / "probe.mp3"
            try:
                asyncio.run(vertonen(SATZ.format(sprech), f))
                score, transkript = punktzahl(model, tok, f, name)
            except Exception as e:  # einzelne Fehler dürfen den Lauf nicht stoppen
                print("Fehler bei", name, art, e)
                continue
            erkannt = SequenceMatcher(None, norm(name), norm(transkript.replace("Heute geht es um", ""))).ratio()
            res.append((art, sprech, score, erkannt, transkript))
            print(f"{name} | {art} | {sprech} | {score:.2f} | {erkannt:.2f} | {transkript}", flush=True)
        if not res:
            continue
        beste = max(res, key=lambda r: r[2])
        ergebnisse[name] = {"beste": beste[1], "art": beste[0],
                            "varianten": [{"art": a, "sprech": s, "punkte": round(p, 3), "erkannt": round(e, 2), "transkript": t} for a, s, p, e, t in res]}
        zeilen.append(f"### {name}\n")
        zeilen.append("| Variante | gesprochen als | Punkte | erkannt | Transkript |\n|---|---|---|---|---|")
        for a, s, p, e, t in sorted(res, key=lambda r: -r[2]):
            zeilen.append(f"| {a}{' ⭐' if (a, s) == beste[:2] else ''} | {s} | {p:.2f} | {e:.0%} | {t} |")
        zeilen.append("")

    OUT.mkdir(exist_ok=True)
    kopf = (f"# Aussprache-Bericht\n\nStimme {VOICE}, Whisper-Modell {MODELL}. Punkte: mittlere Log-Wahrscheinlichkeit "
            "der richtigen Schreibweise (näher an 0 = klingt eher wie der echte Name). ⭐ = beste Variante. "
            "„erkannt“ = Ähnlichkeit des freien Transkripts mit dem Namen.\n\n")
    (OUT / "bericht.md").write_text(kopf + "\n".join(zeilen), encoding="utf-8")
    (OUT / "ergebnis.json").write_text(json.dumps(ergebnisse, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
