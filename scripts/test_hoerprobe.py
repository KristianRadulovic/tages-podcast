"""Einmaliger Test: baut eine Hörprobe so, als wäre Emma neu (wird danach wieder gelöscht)."""
import asyncio, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import edge_tts
from neue_stimmen import hoerprobe
from sprechtext import sprechtext
from build import parse, VOICE, RATE

async def main():
    alle = await edge_tts.list_voices()
    emma = [v for v in alle if v["ShortName"] == "en-US-EmmaMultilingualNeural"]
    _, _, text = parse(Path("episodes/2026-12-03.md"))
    out = Path("docs/test"); out.mkdir(parents=True, exist_ok=True)
    await hoerprobe(emma, sprechtext(text), VOICE, RATE, out / "hoerprobe-test.mp3")
asyncio.run(main())
