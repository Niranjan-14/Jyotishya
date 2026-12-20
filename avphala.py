"""How to read the Ashtakavarga figures, from Jataka Parijata (Vaidyanatha Dikshita; English translation by
V. Subrahmanya Sastri), Adhyaya X, and its notes.
The book's rules used here:
  * A planet gives the result of the benefic dots in the sign it stands in; with 8 counts per sign, benefic dots
    in excess of malefic ones show how much benefit the sign gives (net = benefic - malefic = 2*dots - 8).
  * A planet in its own, exalted or friendly sign, or in an upachaya house (3, 6, 10, 11) from the Lagna or the Moon,
    carries the good result forward; in debilitation, an enemy sign or an apachaya house it fails to sustain it.
    The Moon gives its good result only when she has strength.
  * Transit gauge: add the dots of the Sun, Mars, Mercury, Jupiter, Venus and Saturn, each taken from its own
    Ashtakavarga in the sign it now occupies. The most possible is 48; 24 is a normal, worry-free level, and fewer
    dots mean a less supportive time (the book's worked example with 29 is called free of anxiety).
Everything is a tendency to be read with the rest of the chart."""
from dashaphala import LORD, KN as PKN, _dignity

PL = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
SIX = ["Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
SRC = ("ಜಾತಕ ಪಾರಿಜಾತ ಅಧ್ಯಾಯ X; ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ IX (ಪು. 197–204)", "Jataka Parijata Adh. X; Brihat Jataka ch. IX (pp.197-204)")


def natal(lons, lagna, bav, rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    ratio = {r["planet"]: r["ratio"] for r in rows}
    moon = int(lons["Moon"] // 30) % 12
    out = []
    for p in PL:
        s = int(lons[p] // 30) % 12
        d = bav[p][s]
        net = 2 * d - 8
        dg, _ = _dignity(p, s, lons[p] % 30)
        good_place = dg in ("exalted", "own", "moolatrikona", "friend")
        bad_place = dg in ("debilitated", "enemy")
        h_l, h_m = (s - lagna) % 12 + 1, (s - moon) % 12 + 1
        upa = h_l in (3, 6, 10, 11) or h_m in (3, 6, 10, 11)
        apa = not upa
        weak_moon = p == "Moon" and ratio.get("Moon", 1) < 1
        if d >= 5:
            lvl = "good"
            t = ("ಉತ್ತಮ ಬಿಂದುಗಳು: ಈ ರಾಶಿಯಲ್ಲಿ ಶುಭ ಫಲ ಹೆಚ್ಚು", "More benefic dots than malefic: the sign gives a good result")
        elif d == 4:
            lvl = "mixed"
            t = ("ಶುಭ ಮತ್ತು ಅಶುಭ ಸಮ: ಫಲ ಸಮತೋಲನ", "Benefic and malefic dots equal: a balanced result")
        else:
            lvl = "low"
            t = ("ಅಶುಭ ಬಿಂದುಗಳು ಹೆಚ್ಚು: ಈ ರಾಶಿಯ ಫಲ ದುರ್ಬಲ", "More malefic than benefic dots: the sign gives a weak result")
        mod = []
        if good_place:
            mod.append(("ಸ್ವ, ಉಚ್ಚ ಅಥವಾ ಮಿತ್ರ ರಾಶಿ: ಫಲಕ್ಕೆ ಬೆಂಬಲ", "own, exalted or friendly sign: supports the result"))
        if bad_place:
            mod.append(("ನೀಚ ಅಥವಾ ಶತ್ರು ರಾಶಿ: ಫಲ ಕುಗ್ಗುತ್ತದೆ", "debilitated or enemy sign: reduces the result"))
        if upa:
            mod.append(("ಉಪಚಯ ಸ್ಥಾನ (ಲಗ್ನ ಅಥವಾ ಚಂದ್ರನಿಂದ): ಫಲ ವೃದ್ಧಿ", "upachaya house from the Lagna or Moon: grows the result"))
        else:
            mod.append(("ಅಪಚಯ ಸ್ಥಾನ: ಶುಭ ಫಲ ಸಂಪೂರ್ಣವಾಗಿ ಉಳಿಯದು", "apachaya house: the good result is not fully kept"))
        if weak_moon:
            mod.append(("ಚಂದ್ರನಿಗೆ ಬಲವಿಲ್ಲ: ಶುಭ ಬಿಂದುಗಳಿದ್ದರೂ ಫಲ ಕಡಿಮೆ", "the Moon lacks strength: gives little even with good dots"))
        out.append({"planet": PKN[p] if kn else p, "key": p, "house": h_l, "dots": d, "net": net, "level": lvl,
                    "text": t[i], "notes": [m[i] for m in mod], "source": SRC[i]})
    return out


def transit(bav, lagna, goch_rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    parts = []
    tot = 0
    for r in goch_rows:
        p = r["key"]
        if p not in SIX:
            continue
        s = (lagna + r["from_lagna"] - 1) % 12
        d = bav[p][s]
        tot += d
        lv = "good" if d > 4 else ("mixed" if d == 4 else "low")
        parts.append({"planet": PKN[p] if kn else p, "dots": d, "rasi": r["rasi"], "level": lv, "net": 2 * d - 8})
    if tot >= 24:
        lvl = "good"
        t = ("24 ಅಥವಾ ಹೆಚ್ಚು ಬಿಂದುಗಳು: ಸಾಮಾನ್ಯ, ಚಿಂತೆ ಇಲ್ಲದ ಕಾಲ", "24 or more dots: a normal, worry-free time")
    else:
        lvl = "low"
        t = ("24ಕ್ಕಿಂತ ಕಡಿಮೆ ಬಿಂದುಗಳು: ಕಡಿಮೆ ಬೆಂಬಲದ ಕಾಲ; ಎಚ್ಚರದಿಂದಿರಿ", "Fewer than 24 dots: a less supportive time; take care")
    return {"total": tot, "max": 48, "level": lvl, "text": t[i], "parts": parts, "source": SRC[i]}
