"""Yogas from Brihat Parashara Hora Shastra (Ganesh Dutt Pathak edition, Savitri Thakur Prakashan, uploaded PDF).
Rajayoga, Dhana yoga and Daridra yoga chapters, encoded in our own wording. Only verses whose Sanskrit and Hindi
agree and whose condition can be checked from the chart alone are used. Outcomes are worded as tendencies.
Page numbers are the printed page numbers of that edition. Conditions are read literally: when a verse names
several planets, all of them must join or aspect."""
from dashaphala import LORD, EXALT, KN as PKN, MALEFIC

SRC = "ಬೃಹತ್ ಪರಾಶರ ಹೋರಾಶಾಸ್ತ್ರ", "Brihat Parashara Hora Shastra"
BEN = {"Jupiter", "Venus", "Mercury"}
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
ASPECT = {"Mars": (4, 7, 8), "Jupiter": (5, 7, 9), "Saturn": (3, 7, 10)}   # houses counted from the planet, incl. itself as 1
OWNER = {0: ("Mars",), 1: ("Venus",), 2: ("Mercury",), 3: ("Moon",), 4: ("Sun",), 5: ("Mercury",),
         6: ("Venus",), 7: ("Mars",), 8: ("Jupiter",), 9: ("Saturn",), 10: ("Saturn",), 11: ("Jupiter",)}


class Chart:
    def __init__(self, lons, lagna):
        self.lagna = lagna
        self.sign = {p: int(l // 30) % 12 for p, l in lons.items()}
        self.house = {p: (s - lagna) % 12 + 1 for p, s in self.sign.items()}

    def lord(self, h):
        return LORD[(self.lagna + h - 1) % 12]

    def occ(self, h):
        return [p for p, x in self.house.items() if x == h]

    def aspects_house(self, p, h):
        """Does planet p (one of the seven) cast an aspect on house h? Nodes only conjoin."""
        if p not in SEVEN:
            return False
        d = (h - self.house[p]) % 12 + 1
        return d in ASPECT.get(p, (7,))

    def with_or_aspected(self, p, q):
        """Is planet p joined by, or aspected by, planet q?"""
        if q == p:
            return False
        return self.sign[q] == self.sign[p] or self.aspects_house(q, self.house[p])


def _h(n, kn):
    return f"{n}ನೇ ಭಾವ" if kn else f"{['','1st','2nd','3rd'][n] if n < 4 else str(n)+'th'} house"


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    c = Chart(lons, lagna)
    pn = (lambda p: PKN[p]) if kn else (lambda p: p)
    out = []

    def add(kind, key, title, text, page, verse):
        out.append({"kind": kind, "key": key, "title": title[0] if kn else title[1], "text": text[0] if kn else text[1],
                    "source": f"{SRC[0] if kn else SRC[1]} p.{page}, {'ಶ್ಲೋ' if kn else 'v.'} {verse}"})

    # ---- Dhana yoga, verses 2, 3, 5, 6 (p.228): 5th house in a planet's own sign, planet in it, planets in the 11th
    for verse, owner, with11 in ((2, "Mercury", ("Moon", "Mars")), (3, "Saturn", ("Mercury",)),
                                 (5, "Saturn", ("Mars",)), (6, "Jupiter", ("Moon", "Mars"))):
        if owner in OWNER[(lagna + 4) % 12] and c.house[owner] == 5 and all(c.house[q] == 11 for q in with11):
            a = " ಮತ್ತು ".join(PKN[q] for q in with11)
            add("dhana", f"dhana{verse}", ("ಧನಯೋಗ", "Dhana yoga"),
                (f"5ನೇ ಭಾವ {PKN[owner]}ನ ರಾಶಿ, ಅದರಲ್ಲಿ {PKN[owner]} ಇದ್ದಾನೆ, 11ನೇ ಭಾವದಲ್ಲಿ {a}. ಧನಸಂಪತ್ತಿನ ಪ್ರವೃತ್ತಿ.",
                 f"The 5th house is {owner}'s sign with {owner} in it, and {' and '.join(with11)} in the 11th. A tendency towards wealth."),
                228, verse)

    # ---- Dhana yoga, verses 7, 8, 10, 11, 12 (p.229): lagna in a planet's sign, that planet in lagna, with the named planets
    sets = {7: ("Sun", ("Mars", "Jupiter")), 8: ("Moon", ("Jupiter", "Mars")), 10: ("Jupiter", ("Mercury", "Mars")),
            11: ("Mercury", ("Saturn", "Venus")), 12: ("Venus", ("Saturn", "Mercury"))}
    for verse, (owner, need) in sets.items():
        if owner in OWNER[lagna] and c.house[owner] == 1 and all(c.with_or_aspected(owner, q) for q in need):
            a = " ಮತ್ತು ".join(PKN[q] for q in need)
            add("dhana", f"dhana{verse}", ("ಧನಯೋಗ", "Dhana yoga"),
                (f"ಲಗ್ನ {PKN[owner]}ನ ರಾಶಿ, ಲಗ್ನದಲ್ಲಿ {PKN[owner]} ಇದ್ದು {a} ಯುತ/ದೃಷ್ಟ. ಧನಸಂಪತ್ತಿನ ಪ್ರವೃತ್ತಿ.",
                 f"The lagna is {owner}'s sign with {owner} in it, joined or aspected by {' and '.join(need)}. A tendency towards wealth."),
                229, verse)

    # ---- Rajayoga verse 24 (p.226): benefics in 1, 2, 4 and a malefic in the 3rd
    if all(any(p in BEN or p == "Moon" for p in c.occ(h)) for h in (1, 2, 4)) and any(p in MALEFIC for p in c.occ(3)):
        add("raja", "raja24", ("ಅಧಿಕಾರ ಯೋಗ", "Authority yoga"),
            ("ಲಗ್ನ, 2 ಮತ್ತು 4ನೇ ಭಾವಗಳಲ್ಲಿ ಶುಭಗ್ರಹ, 3ನೇ ಭಾವದಲ್ಲಿ ಪಾಪಗ್ರಹ. ಅಧಿಕಾರ ಮತ್ತು ಗೌರವದ ಪ್ರವೃತ್ತಿ.",
             "Benefics in the 1st, 2nd and 4th and a malefic in the 3rd. A tendency towards authority and standing."), 225, 24)
    # ---- Rajayoga verse 25: an exalted Moon, Jupiter or Venus in the 2nd house
    for p in ("Moon", "Jupiter", "Venus"):
        if c.house[p] == 2 and c.sign[p] == EXALT[p]:
            add("raja", f"raja25_{p}", ("ಧನಲಾಭ ಯೋಗ", "Wealth-gain yoga"),
                (f"{PKN[p]} ಉಚ್ಚದಲ್ಲಿ 2ನೇ ಭಾವದಲ್ಲಿ. ಲಕ್ಷ್ಮೀ ಪ್ರಾಪ್ತಿಯ ಪ್ರವೃತ್ತಿ.", f"{p} exalted in the 2nd house. A tendency towards gain of wealth."), 225, 25)

    # ---- Daridra yoga: areas needing care in finances (pp.230-231). Maraka lords = lords of the 2nd and 7th.
    mar = {c.lord(2), c.lord(7)}
    ll = c.lord(1)

    def touched(p):
        return any(c.with_or_aspected(p, m) for m in mar if m != p)

    def care(verse, page, kn_t, en_t):
        add("care", f"care{verse}", ("ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ", "Care in finances"), (kn_t, en_t), page, verse)

    if c.house[ll] == 12 and c.house[c.lord(12)] == 1 and touched(ll):
        care(1, 230, "ಲಗ್ನೇಶ 12ರಲ್ಲಿ, ವ್ಯಯೇಶ ಲಗ್ನದಲ್ಲಿ, ಮಾರಕೇಶನ ಯುತಿ/ದೃಷ್ಟಿ. ಹಣಕಾಸಿನ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ.",
             "Lagna lord in the 12th, the 12th lord in lagna, with a maraka lord joining or aspecting. Needs care with money.")
    if "Ketu" in c.occ(1) and c.sign["Moon"] == c.sign["Ketu"] and c.house[ll] == 8 and touched(ll):
        care(3, 230, "ಲಗ್ನ ಮತ್ತು ಚಂದ್ರ ಕೇತುವಿನೊಂದಿಗೆ, ಲಗ್ನೇಶ 8ರಲ್ಲಿ ಮಾರಕೇಶನ ಯುತಿ/ದೃಷ್ಟಿ. ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ.",
             "Lagna and Moon with Ketu and the lagna lord in the 8th with a maraka lord. Needs care with money.")
    if c.house[ll] in (6, 8, 12) and any(p in MALEFIC and p != ll and c.sign[p] == c.sign[ll] for p in c.sign) and touched(ll):
        care(4, 230, "ಲಗ್ನೇಶ ಪಾಪಗ್ರಹದೊಂದಿಗೆ 6/8/12ರಲ್ಲಿ, ಮಾರಕೇಶನ ಯುತಿ/ದೃಷ್ಟಿ. ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ.",
             "Lagna lord with a malefic in the 6th, 8th or 12th, with a maraka lord joining or aspecting. Needs care with money.")
    if c.house[c.lord(5)] == 6 and c.house[c.lord(9)] == 12 and (touched(c.lord(5)) and touched(c.lord(9))):
        care(6, '230-231', "ಪಂಚಮೇಶ 6ರಲ್ಲಿ, ಭಾಗ್ಯೇಶ 12ರಲ್ಲಿ, ಮಾರಕೇಶನ ದೃಷ್ಟಿ. ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ.",
             "5th lord in the 6th, 9th lord in the 12th, with a maraka lord. Needs care with money.")
    ex = {c.lord(10), c.lord(9)}
    if any(p in MALEFIC and p not in ex and any(c.with_or_aspected(p, m) for m in mar if m != p) for p in c.occ(1)):
        care(7, 231, "ಲಗ್ನದಲ್ಲಿ ಪಾಪಗ್ರಹ (ಕರ್ಮೇಶ, ಭಾಗ್ಯೇಶರಲ್ಲದ), ಮಾರಕೇಶನ ಯುತಿ/ದೃಷ್ಟಿ. ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ.",
             "A malefic (other than the 10th or 9th lord) in lagna, with a maraka lord joining or aspecting. Needs care with money.")
    return out
