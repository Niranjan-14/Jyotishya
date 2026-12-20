"""Saravali (Kalyana Varma; R. Santhanam's translation, Vol. 2): ch. 38 (the planet that is strongest among Jupiter,
Venus, Saturn, Mars and Mercury gives the element, and so the nature, of the person, v.5-10 and 16-21) and ch. 39
(combinations said to weaken the results of Raja yogas).  Lines about poverty, sickness and dreams are softened or
left out; everything is a tendency.  The pairing of Saturn, Mars and Venus with the windy, bilious and phlegmatic
temperaments follows the book's own pairing of those planets with air, fire and water."""
import yogas as Y
from dashaphala import LORD, EXALT, DEBIL, FRIEND, COMBUST, KN as PKN
from bala import OWN
from chart import navamsa_rasi

SRC = ("ಸಾರಾವಳಿ", "Saravali")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = ("Mercury", "Jupiter", "Venus")
MAL = ("Sun", "Mars", "Saturn")
KEND = (1, 4, 7, 10)

TATTVA = {
 "Jupiter": (("ಆಕಾಶ ತತ್ತ್ವ", "Ether (Akasha)"),
             ("ವ್ಯಾಕರಣ ಮತ್ತು ಪದಾರ್ಥ ಜ್ಞಾನದಲ್ಲಿ ಕುಶಲ, ನ್ಯಾಯಬುದ್ಧಿ, ಧೈರ್ಯ, ವಿದ್ಯಾವಂತ, ಎತ್ತರದ ಶರೀರ ಮತ್ತು ಅಗಲ ಮುಖ",
              "skilled in grammar and the meaning of words, a sense of justice, bold, learned, tall with a broad face")),
 "Venus": (("ಜಲ ತತ್ತ್ವ", "Water (Jala)"),
           ("ಆಕರ್ಷಕ ವ್ಯಕ್ತಿತ್ವ, ಭಾರ ಹೊರುವ ಸಹನೆ, ಮಧುರ ಮಾತು, ಅನೇಕ ಮಿತ್ರರು, ನಾಯಕತ್ವ; ಧೈರ್ಯ ಸ್ಥಿರವಾಗಿರದ ಪ್ರವೃತ್ತಿ",
            "a charming presence, patience under heavy loads, sweet speech, many friends, leadership; boldness that does not always last")),
 "Saturn": (("ವಾಯು ತತ್ತ್ವ", "Air (Vayu)"),
            ("ಕೃಶ ಶರೀರ, ಬೇಗ ಕೋಪ, ಕೆಲಸದಲ್ಲಿ ಮಗ್ನತೆ, ಸಂಚಾರ ಪ್ರವೃತ್ತಿ, ಉದಾರತೆ, ಗೌರವರ್ಣ ಮತ್ತು ನಾಯಕತ್ವ",
             "a lean body, quick anger, deep absorption in work, a wandering bent, generosity, a fair complexion and leadership")),
 "Mars": (("ಅಗ್ನಿ ತತ್ತ್ವ", "Fire (Agni)"),
          ("ಪರಾಕ್ರಮ, ತೀಕ್ಷ್ಣ ಬುದ್ಧಿ, ವಿದ್ಯಾವಂತ, ಕೃಶ ಮತ್ತು ಎತ್ತರದ ಶರೀರ, ಹೆಚ್ಚು ಹಸಿವು; ವಿರೋಧ ಭಾವದ ಪ್ರವೃತ್ತಿ",
           "valour, a sharp mind, learning, a lean and tall body, a strong appetite; a lean to hostility")),
 "Mercury": (("ಪೃಥ್ವಿ ತತ್ತ್ವ", "Earth (Prithvi)"),
             ("ಶರೀರದಲ್ಲಿ ಸುಗಂಧ, ಭೋಗ ಸೌಕರ್ಯ, ಗಂಭೀರ ಧ್ವನಿ, ಸ್ಥಿರ ಸ್ವಭಾವ ಮತ್ತು ಪರಾಕ್ರಮ",
              "a pleasant bodily fragrance, enjoyment of comforts, a deep voice, a steady nature and prowess")),
}
TEMPER = {
 "Saturn": (("ವಾತ ಪ್ರಕೃತಿ", "Windy temperament"),
            ("ಹೆಚ್ಚು ಮಾತು, ವೇಗದ ನಡಿಗೆ, ಜಲ ಪ್ರಯಾಣದ ಆಸಕ್ತಿ, ಸಂಗೀತ ಜ್ಞಾನ, ಮಿತ್ರರನ್ನು ಗಳಿಸುವ ಕುಶಲತೆ; ಶೀತ ಸಹಿಸದ ಮತ್ತು ಹಣಕಾಸು ಏರುಪೇರಿನ ಪ್ರವೃತ್ತಿ, ಕೋಪ",
             "much talk, a quick walk, a liking for travel by water, knowledge of music, skill in making friends; a lean to feel the cold, uneven finances and irritability")),
 "Mars": (("ಪಿತ್ತ ಪ್ರಕೃತಿ", "Bilious temperament"),
          ("ಹೆಚ್ಚು ಬುದ್ಧಿ, ಸುಲಭ ತೃಪ್ತಿ, ದೊಡ್ಡ ಕಣ್ಣು ಮತ್ತು ಉಗುರು, ನಿರ್ಭಯ, ವಿದ್ವತ್ತು, ತಂಪು ವಸ್ತುಗಳ ಇಷ್ಟ, ಎಲ್ಲರ ಮೇಲೆ ಪ್ರೀತಿ, ಆಹಾರದ ಇಷ್ಟ; ಶಾಖ ಸಹಿಸದ ಪ್ರವೃತ್ತಿ",
           "great intelligence, easy contentment, large eyes and nails, fearless, scholarly, fond of cool things, affection for all, fond of food; a lean to dislike heat")),
 "Venus": (("ಕಫ ಪ್ರಕೃತಿ", "Phlegmatic temperament"),
           ("ಧನವಂತ, ಧೈರ್ಯ ಮತ್ತು ಬಲ, ಆಕರ್ಷಕ ಶರೀರ, ಕೃತಜ್ಞತೆ, ಎಲ್ಲರೊಂದಿಗೆ ಸ್ನೇಹ, ಹಿರಿಯರ ಗೌರವ, ಸಿಹಿ ಪಾನೀಯದ ಇಷ್ಟ",
            "wealthy, brave and strong, a charming body, gratitude, friendliness to all, respect for elders, fond of sweet drinks")),
}


def compute(lons, lagna, lagdeg, shad_rows, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    sg, hs = ch.sign, ch.house
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    nav = {p: navamsa_rasi(lons[p]) for p in SEVEN}
    out = []
    src = lambda sl: f"{SRC[i]} {'ಅಧ್ಯಾಯ' if i == 0 else 'Ch.'} {sl[0]}, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl[1]}"

    # ch. 38: the strongest of Jupiter, Venus, Saturn, Mars, Mercury
    five = sorted(TATTVA, key=lambda p: -ratio.get(p, 0))
    top = five[0]
    t = TATTVA[top]
    out.append({"kind": "raja", "key": "sv38_tattva", "title": (f"ಪ್ರಧಾನ ತತ್ತ್ವ: {t[0][i]}" if i == 0 else f"Dominant element: {t[0][i]}"),
                "text": (f"{PKN[top]} ಐದು ಗ್ರಹಗಳಲ್ಲಿ ಅತಿ ಬಲಿಷ್ಠ — " if i == 0 else f"{top} is the strongest of the five — ") + t[1][i],
                "source": src(("38", "6-10"))})
    if top in TEMPER:
        te = TEMPER[top]
        out.append({"kind": "raja", "key": "sv38_temper", "title": (f"ಪ್ರಕೃತಿ: {te[0][i]}" if i == 0 else f"Nature: {te[0][i]}"), "text": te[1][i], "source": src(("38", "16-21"))})

    # ch. 39: combinations that weaken Raja yogas
    deb = [p for p in SEVEN if sg[p] == DEBIL[p]]
    enemy = lambda p: LORD[sg[p]] in FRIEND[p][1]

    def comb(p):
        if p == "Sun":
            return False
        d = abs((lons[p] - lons["Sun"] + 180) % 360 - 180)
        return d < COMBUST[p]
    asp = lambda a, b: a != b and ch.aspects_house(a, hs[b])
    el = (lons["Moon"] - lons["Sun"]) % 360
    mdeg = lons["Moon"] % 30
    ni = int(mdeg // (30 / 9))
    mtype = sg["Moon"] % 3   # 0 movable, 1 fixed, 2 dual
    last = (mtype == 0 and ni == 8) or (mtype == 1 and ni == 7) or (mtype == 2 and ni == 0)
    lnav = None
    bad = []

    def B(sl, kn, en, cond):
        try:
            if cond():
                bad.append((sl, kn, en))
        except Exception:
            pass
    B(2, "ಕುಜ, ಶನಿ, ಗುರು, ಸೂರ್ಯರಲ್ಲಿ ಎರಡು ಅಥವಾ ಹೆಚ್ಚು ನೀಚದಲ್ಲಿ, ಒಂದು ಲಗ್ನದಲ್ಲಿ; ಚಂದ್ರ ವೃಶ್ಚಿಕದಲ್ಲಿ",
      "Two or more of Mars, Saturn, Jupiter and the Sun are debilitated, one in the Lagna, with the Moon in Vrischika",
      lambda: len([p for p in ("Mars", "Saturn", "Jupiter", "Sun") if p in deb]) >= 2 and any(hs[p] == 1 for p in deb if p in ("Mars", "Saturn", "Jupiter", "Sun")) and sg["Moon"] == 7)
    B(3, "ಕ್ಷೀಣ ಚಂದ್ರ ಯಾವ ಗ್ರಹದ ದೃಷ್ಟಿಯೂ ಇಲ್ಲದೆ ಚರರಾಶಿಯ ಕೊನೆಯ, ಸ್ಥಿರರಾಶಿಯ ಎಂಟನೇ ಅಥವಾ ದ್ವಿಸ್ವಭಾವರಾಶಿಯ ಮೊದಲ ನವಾಂಶದಲ್ಲಿ",
      "A waning Moon with no aspect from any planet, in the last navamsa of a movable sign, the 8th of a fixed sign or the 1st of a dual sign",
      lambda: el > 180 and last and not any(asp(p, "Moon") for p in SEVEN if p != "Moon"))
    B(4, "ಪಾಪಗ್ರಹರೆಲ್ಲ ಕೇಂದ್ರದಲ್ಲಿ ನೀಚ ಅಥವಾ ಶತ್ರು ರಾಶಿಯಲ್ಲಿ; ಶುಭಗ್ರಹರೆಲ್ಲ ೬, ೮, ೧೨ರಲ್ಲಿ",
      "All malefics in kendras in debilitation or enemy signs, and all benefics in the 6th, 8th and 12th",
      lambda: all(hs[p] in KEND and (p in deb or enemy(p)) for p in MAL) and all(hs[p] in (6, 8, 12) for p in BEN))
    B(5, "ವರ್ಗೋತ್ತಮ ಲಗ್ನಕ್ಕೆ ಯಾವ ಗ್ರಹದ ದೃಷ್ಟಿಯೂ ಇಲ್ಲ", "A vargottama Lagna aspected by no planet",
      lambda: navamsa_rasi(lagna * 30 + lagdeg) == lagna and not any(ch.aspects_house(p, 1) for p in SEVEN))
    B(6, "ಕುಂಭ ಲಗ್ನ; ಮೂರು ಗ್ರಹಗಳು ನೀಚದಲ್ಲಿ; ಗುರು ಅಸ್ತ ಅಥವಾ ನೀಚ; ಯಾವ ಗ್ರಹವೂ ಉಚ್ಚದಲ್ಲಿಲ್ಲ",
      "Kumbha Lagna with three planets debilitated, Jupiter combust or debilitated, and no planet exalted",
      lambda: lagna == 10 and len(deb) >= 3 and ("Jupiter" in deb or comb("Jupiter")) and not any(sg[p] == EXALT[p] for p in SEVEN))
    B(7, "ಕೇಂದ್ರದಲ್ಲಾಗಲಿ ಚಂದ್ರನೊಂದಿಗಾಗಲಿ ಶುಭಗ್ರಹರಿಲ್ಲ; ನಾಲ್ಕು ಗ್ರಹಗಳು ನೀಚ, ಅಸ್ತ ಅಥವಾ ಶತ್ರು ರಾಶಿಯಲ್ಲಿ",
      "No benefic in a kendra or with the Moon, and four planets fallen, combust or in enemy signs",
      lambda: not any(hs[p] in KEND or sg[p] == sg["Moon"] for p in BEN) and len([p for p in SEVEN if p in deb or comb(p) or (p != "Sun" and p != "Moon" and enemy(p))]) >= 4)
    B(8, "ಸೂರ್ಯ ಸ್ವನವಾಂಶದಲ್ಲಿ; ಚಂದ್ರ ಅಸ್ತ, ಪಾಪ ದೃಷ್ಟಿಯಲ್ಲಿದ್ದು ಶುಭ ದೃಷ್ಟಿ ಇಲ್ಲ", "Sun in its own navamsa while the Moon is combust, aspected by malefics and not by benefics",
      lambda: nav["Sun"] == 4 and comb("Moon") and any(asp(m, "Moon") for m in ("Mars", "Saturn")) and not any(asp(b, "Moon") for b in BEN))
    B(10, "ಐದು ಗ್ರಹಗಳು ನೀಚದಲ್ಲಿ", "Five planets debilitated", lambda: len(deb) >= 5)
    B(15, "ಸೂರ್ಯ ತುಲಾದ ೯–೧೧ ಅಂಶದಲ್ಲಿ (ಗಾಢ ನೀಚ)", "The Sun in deep debilitation, about 9° to 11° of Tula", lambda: sg["Sun"] == 6 and 9 <= lons["Sun"] % 30 <= 11)
    B(18, "ಮಕರ ಲಗ್ನದಲ್ಲಿ ಗುರು; ಚಂದ್ರ ಕರ್ಕಾಟಕದಲ್ಲಿಲ್ಲ", "Jupiter in a Makara Lagna with the Moon not in Karka",
      lambda: lagna == 9 and sg["Jupiter"] == 9 and sg["Moon"] != 3)
    B(20, "ಮೂರು ಅಥವಾ ಹೆಚ್ಚು ಗ್ರಹಗಳು ನೀಚದಲ್ಲಿ", "Three or more planets debilitated", lambda: len(deb) >= 3)
    B(21, "ಐದು ಗ್ರಹಗಳು ಶತ್ರು ರಾಶಿ ಅಥವಾ ಅಸ್ತದಲ್ಲಿ; ಸೂರ್ಯ ಚಂದ್ರರು ಉಚ್ಚದಲ್ಲಿಲ್ಲ", "Five planets in enemy signs or combust, with neither the Sun nor the Moon exalted",
      lambda: len([p for p in SEVEN if p not in ("Sun", "Moon") and (enemy(p) or comb(p))]) >= 5 and sg["Sun"] != EXALT["Sun"] and sg["Moon"] != EXALT["Moon"])
    B(22, "ಶುಕ್ರ ನೀಚ ನವಾಂಶದಲ್ಲಿ (ಕನ್ಯಾ)", "Venus in its debilitation navamsa (Kanya)", lambda: nav["Venus"] == 5)
    skip = set()
    for sl, kn, en in bad:
        if sl in skip:
            continue
        out.append({"kind": "care", "key": f"sv39_{sl}", "title": f"{SRC[i]} · {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}",
                    "text": (f"{kn} — ರಾಜಯೋಗಗಳ ಫಲ ಕುಂದುವ ಪ್ರವೃತ್ತಿ; ಸ್ಥಾನ ಮತ್ತು ಧನ ಉಳಿಸಿಕೊಳ್ಳಲು ಎಚ್ಚರ ಅಗತ್ಯ" if i == 0 else
                             f"{en} — the results of Raja yogas may fall short; care is needed to keep one's standing and means"),
                    "source": src(("39", sl))})
    return out
