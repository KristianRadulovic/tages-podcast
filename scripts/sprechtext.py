"""Macht aus dem Skript einen Text, den die Sprachausgabe flüssig vorlesen kann.

1. Aussprache-Wörterbuch (aussprache.json): schreibt Namen und Begriffe so um,
   wie die deutsche Stimme sie richtig ausspricht (z. B. "Jensen Huang" -> "Dschensen Huang").
2. Zahlen, Prozente, Uhrzeiten und Daten, die noch als Ziffern im Text stehen,
   werden in Worte umgewandelt (z. B. "15.000" -> "fünfzehntausend").

Das Skript in episodes/ bleibt unverändert gut lesbar; umgewandelt wird nur für die Audiodatei.
"""
import json
import re
from pathlib import Path

from num2words import num2words

ROOT = Path(__file__).resolve().parent.parent
LEXIKON = ROOT / "aussprache.json"

MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]


def zahl(n: int) -> str:
    return num2words(n, lang="de")


def ordinal(n: int) -> str:
    # "am dritten Dezember" ist im Podcast der häufigste Fall
    return num2words(n, lang="de", to="ordinal") + "n"


def dezimal(ganz: str, nachkomma: str) -> str:
    ganz_wort = zahl(int(ganz.replace(".", "")))
    nachkomma = nachkomma.rstrip("0")
    if not nachkomma:
        return ganz_wort
    # bis zu zwei Nachkommastellen als Zahl ("Komma fünfundzwanzig" klingt natürlicher als "Komma zwei fünf")
    if len(nachkomma) <= 2 and not nachkomma.startswith("0"):
        return f"{ganz_wort} Komma {zahl(int(nachkomma))}"
    return f"{ganz_wort} Komma " + " ".join(zahl(int(z)) for z in nachkomma)


def aussprache(text: str) -> str:
    if not LEXIKON.exists():
        return text
    eintraege = json.loads(LEXIKON.read_text(encoding="utf-8"))
    # längere Einträge zuerst, damit "Jensen Huang" vor "Huang" greift
    for wort in sorted(eintraege, key=len, reverse=True):
        text = re.sub(rf"(?<![\wÄÖÜäöüß]){re.escape(wort)}(?![\wÄÖÜäöüß])", eintraege[wort], text)
    return text


def zahlen(text: str) -> str:
    # Uhrzeit: 7:30 Uhr -> sieben Uhr dreißig
    def uhr(m):
        h, mi = int(m.group(1)), int(m.group(2))
        return f"{zahl(h)} Uhr" + (f" {zahl(mi)}" if mi else "")
    text = re.sub(r"\b(\d{1,2})[:.](\d{2})\s*Uhr\b", uhr, text)

    # Datum: 3.12.2026 / 3.12. / 3. Dezember -> dritten Dezember (zweitausendsechsundzwanzig)
    def datum(m):
        tag, monat, jahr = int(m.group(1)), int(m.group(2)), m.group(3)
        if not (1 <= monat <= 12 and 1 <= tag <= 31):
            return m.group(0)
        s = f"{ordinal(tag)} {MONATE[monat - 1]}"
        return s + (f" {zahl(int(jahr))}" if jahr else "")
    text = re.sub(r"\b(\d{1,2})\.(\d{1,2})\.(\d{4})?(?!\d)", datum, text)
    monate = "|".join(MONATE)
    text = re.sub(rf"\b(\d{{1,2}})\.\s*({monate})\b", lambda m: f"{ordinal(int(m.group(1)))} {m.group(2)}", text)

    # Prozent: "2,3 %" / "2,3%" -> "2,3 Prozent" (Zahl wird unten umgewandelt)
    text = re.sub(r"(\d)\s*%", r"\1 Prozent", text)
    text = text.replace("%", " Prozent")

    # Dezimalzahlen mit Tausenderpunkten: 24.350,5 / 2,35
    text = re.sub(r"\b(\d{1,3}(?:\.\d{3})+|\d+),(\d+)\b", lambda m: dezimal(m.group(1), m.group(2)), text)
    # Ganze Zahlen mit Tausenderpunkten: 15.000
    text = re.sub(r"\b\d{1,3}(?:\.\d{3})+\b", lambda m: zahl(int(m.group(0).replace(".", ""))), text)
    # Übrige ganze Zahlen
    text = re.sub(r"\b\d+\b", lambda m: zahl(int(m.group(0))), text)

    # "eins Prozent" -> "ein Prozent" usw.
    text = re.sub(r"\beins (Prozent|Prozentpunkt|Punkt|Tor|Euro|Dollar|Jahr|Spiel|Satz)\b", r"ein \1", text)
    text = re.sub(r"\beins (Million|Milliarde|Billion)\b", r"eine \1", text)

    # Vorzeichen und Zeichen, die sonst stocken
    text = text.replace("+", " plus ").replace("–", ", ").replace("—", ", ").replace("&", " und ")
    return re.sub(r"[ \t]{2,}", " ", text)


ABKUERZUNGEN = {
    "z. B.": "zum Beispiel", "z.B.": "zum Beispiel", "bzw.": "beziehungsweise",
    "u. a.": "unter anderem", "ca.": "circa", "Mio.": "Millionen", "Mrd.": "Milliarden",
    "Nr.": "Nummer", "usw.": "und so weiter", "d. h.": "das heißt", "vs.": "gegen",
}


def abkuerzungen(text: str) -> str:
    for kurz, lang in ABKUERZUNGEN.items():
        text = text.replace(kurz, lang)
    return text


# Serbische, bosnische und kroatische Namen (Vučić, Džeko, Đoković ...): Die deutsche Stimme kennt
# die Sonderzeichen nicht. Wörter mit č, ć, š, ž, đ werden deshalb nach deutschen Lautregeln
# umgeschrieben (c -> z, v -> w, h -> ch, č/ć -> tsch, dž/đ -> dsch, š -> sch, ž -> sch).
# Einträge in aussprache.json haben Vorrang, weil sie vorher angewendet werden.
SUEDSLAWISCH = re.compile(r"\b\w*[čćšžđČĆŠŽĐ]\w*\b")


def _suedslawisch_wort(w: str) -> str:
    regeln = [("dž", "dsch"), ("Dž", "Dsch"), ("đ", "dsch"), ("Đ", "Dsch"), ("lj", "lj"),
              ("č", "tsch"), ("ć", "tsch"), ("Č", "Tsch"), ("Ć", "Tsch"), ("š", "sch"), ("Š", "Sch"),
              ("ž", "sch"), ("Ž", "Sch")]
    # erst die Buchstaben ohne Häkchen, dann die Häkchen-Buchstaben
    w = re.sub(r"(?<!s)c(?!h)", "z", w).replace("C", "Z")
    w = w.replace("v", "w").replace("V", "W")
    w = re.sub(r"(?<![csCSz])h", "ch", w)
    for a, b in regeln:
        w = w.replace(a, b)
    return w


def suedslawisch(text: str) -> str:
    return SUEDSLAWISCH.sub(lambda m: _suedslawisch_wort(m.group(0)), text)


def sprechtext(text: str) -> str:
    return zahlen(abkuerzungen(suedslawisch(aussprache(text))))


if __name__ == "__main__":
    import sys
    print(sprechtext(sys.stdin.read()))
