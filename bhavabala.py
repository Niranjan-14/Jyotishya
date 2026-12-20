"""Strength of the twelve houses (bhavas) from Jataka Parijata (Vaidyanatha Dikshita; English translation by
V. Subrahmanya Sastri), Adhyaya XI, slokas 1-10, the opening rules on judging any bhava.
A house is judged from: benefics (Mercury, Jupiter, Venus) or its lord occupying or aspecting it; malefics (Sun, Mars,
Saturn, and Rahu/Ketu by conjunction) occupying or aspecting it; where its lord stands (kendra/trikona from the Lagna
is good; the 6th, 8th or 12th from the house is bad; combust, debilitated or in an enemy sign is weak); and whether
the lord of the 6th, 8th or 12th sits in it. The Moon is not counted as benefic or malefic here.
This is a general indicator of how well a house is supported, not a prediction. Results are worded as tendencies."""
from dashaphala import LORD, DEBIL, COMBUST, KN as PKN, _dignity, _rel
from yogas import Chart

BEN = ("Mercury", "Jupiter", "Venus")
MAL = ("Sun", "Mars", "Saturn")
NODES = ("Rahu", "Ketu")
SRC = ("ಜಾತಕ ಪಾರಿಜಾತ", "Jataka Parijata")

R = {  # reason key: (kn, en, sloka)
 "ben": ("ಶುಭ ಗ್ರಹ ಅಥವಾ ಭಾವಾಧಿಪನ ಸಂಬಂಧ, ಪಾಪಗ್ರಹ ಇಲ್ಲ", "supported by a benefic or its own lord, with no malefic on it", "1-2"),
 "kt": ("ಭಾವಾಧಿಪ ಕೇಂದ್ರ ಅಥವಾ ತ್ರಿಕೋಣದಲ್ಲಿ ಬಲವಾಗಿದ್ದಾನೆ", "its lord is strong in a kendra or trikona from the Lagna", "5"),
 "own": ("ಭಾವಾಧಿಪ ಸ್ವ, ಉಚ್ಚ ಅಥವಾ ಮಿತ್ರ ರಾಶಿಯಲ್ಲಿ", "its lord is in own, exalted or friendly sign", "9-10"),
 "dus": ("ಭಾವಾಧಿಪ ಆ ಭಾವದಿಂದ 6, 8 ಅಥವಾ 12ನೇ ಸ್ಥಾನದಲ್ಲಿ", "its lord is in the 6th, 8th or 12th from it", "4"),
 "dlord": ("6, 8 ಅಥವಾ 12ನೇ ಭಾವದ ಅಧಿಪ ಈ ಭಾವದಲ್ಲಿ", "the lord of the 6th, 8th or 12th sits in it", "4"),
 "wk": ("ಭಾವಾಧಿಪ ಅಸ್ತ, ನೀಚ ಅಥವಾ ಶತ್ರು ರಾಶಿಯಲ್ಲಿ", "its lord is combust, debilitated or in an enemy sign", "7-8"),
 "mal": ("ಪಾಪಗ್ರಹರ ಪ್ರಭಾವ, ಶುಭ ದೃಷ್ಟಿ ಇಲ್ಲ", "influenced by malefics with no benefic aspect", "6"),
 "mix": ("ಶುಭ ಮತ್ತು ಪಾಪಗ್ರಹ ಎರಡರ ಪ್ರಭಾವ", "influenced by both benefics and malefics", "6"),
}
GOOD = ("ben", "kt", "own")


def compute(lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    c = Chart(lons, lagna)
    ratio = {r["planet"]: r["ratio"] for r in rows}
    sun = lons["Sun"]
    out = []
    for h in range(1, 13):
        L = LORD[(lagna + h - 1) % 12]
        hl = c.house[L]
        rel = (hl - h) % 12 + 1
        occ = c.occ(h)
        asp = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
               if c.house[p] != h and c.aspects_house(p, h)]
        inf = set(occ) | set(asp)
        ben_in = (inf & set(BEN)) or (L in inf)
        mal_in = (inf & set(MAL)) or (set(occ) & set(NODES))
        dg, _ = _dignity(L, c.sign[L], lons[L] % 30)
        strong = dg in ("exalted", "own", "moolatrikona", "friend") or (dg == "neutral" and ratio.get(L, 0) >= 1)
        comb = L in COMBUST and L != "Sun" and min((lons[L] - sun) % 360, (sun - lons[L]) % 360) < COMBUST[L]
        wk = comb or dg in ("debilitated", "enemy")
        dlord = [p for p in occ if p in LORD and any(LORD[(lagna + d - 1) % 12] == p for d in (6, 8, 12)) and p != L]
        keys = []
        good = []
        bad = []
        if ben_in and not mal_in:
            good.append("ben")
        if hl in (1, 4, 5, 7, 9, 10) and strong and not wk:
            good.append("kt")
        if dg in ("exalted", "own", "moolatrikona", "friend") and not comb:
            good.append("own")
        if rel in (6, 8, 12) and L != "":
            bad.append("dus")
        if dlord:
            bad.append("dlord")
        if wk:
            bad.append("wk")
        if mal_in and not (inf & set(BEN)):
            bad.append("mal")
        mix = bool(mal_in) and bool(inf & set(BEN))
        severe = "dus" in bad or "dlord" in bad
        if severe and (inf & set(BEN)):
            status = "mixed"          # sloka 4: a benefic aspect changes the effect
        elif severe or (bad and not good):
            status = "weak"
        elif good and not bad:
            status = "strong"
        else:
            status = "mixed"
        reasons = good + bad + (["mix"] if mix else [])
        out.append({"house": h, "lord": PKN[L] if kn else L, "lord_house": hl, "status": status,
                    "reasons": [R[k][i] for k in reasons],
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XI, {'ಶ್ಲೋ' if kn else 'sl.'} 1–10"})
    return out
