"""Einmaliger Test (wird danach gelöscht): Folge so vertonen, als wäre Emma neu."""
import asyncio, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import edge_tts
from neue_stimmen import folge_mit_hoerprobe
from sprechtext import sprechtext
from build import parse, VOICE, RATE

async def main():
    emma = [v for v in await edge_tts.list_voices() if v["ShortName"] == "en-US-EmmaMultilingualNeural"]
    _, _, text = parse(Path("episodes/2026-12-03.md"))
    text = " ".join(sprechtext(text).split()[:450])  # nur ca. drei Minuten für den Test
    out = Path("docs/test"); out.mkdir(parents=True, exist_ok=True)
    await folge_mit_hoerprobe(emma, text, VOICE, RATE, out / "hoerprobe-test.mp3")
asyncio.run(main())
