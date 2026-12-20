"""Nabhasa yogas from Brihat Jataka (Varahamihira; English translation with notes), Adhyaya XII, slokas 1-19,
book pp.249-277. They depend only on where the seven planets (Sun to Saturn) stand from the Lagna.
Rules used, following the book and its commentary:
  * Akriti yogas (20): the seven planets occupy exactly the houses of the named pattern (Gada, Sakata, ...).
    Vajra and Yava are not encoded: the author himself doubts they can occur (sloka 6).
  * If an Akriti yoga is present, the other groups are set aside (sloka 12 and note).
  * Dala yogas: Mala (the three benefics Mercury, Jupiter, Venus in three kendras, no malefic in a kendra) and
    Sarpa (the three malefics Sun, Mars, Saturn likewise); the Moon is left out of account.
  * Asraya yogas: all seven planets in movable (Rajju), fixed (Musala) or dual (Nala) signs. A single sign is Gola.
  * Sankhya yogas by the number of signs occupied (7 Vallaki ... 1 Gola); used only when none of the above applies.
The book says these results are felt through life. Everything is worded as tendencies."""
import grahabhava as G

T = G.T
T.update({
 "envy_care": ("ಅಸೂಯೆ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "area needing care: envy"),
 "kin_care": ("ಬಂಧು-ಮಿತ್ರರ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: relatives and friends"),
 "mind_care": ("ಮಾನಸಿಕ ಚಿಂತೆ — ಎಚ್ಚರ", "area needing care: mental worry"),
 "arts": ("ಕಲೆ-ಸಂಗೀತದಲ್ಲಿ ಒಲವು", "inclined to arts and music"),
 "early_late": ("ಆರಂಭ ಮತ್ತು ಅಂತ್ಯದಲ್ಲಿ ಸುಖ", "happiness early and late in life"),
})
PL = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
# key: (kn name, en name, sloka, page, tags)
Y = {
 "rajju": ("ರಜ್ಜು", "Rajju", 11, 268, "videsha wander envy_care"),
 "musala": ("ಮುಸಲ", "Musala", 11, 268, "mani dhani uddyami"),
 "nala": ("ನಲ", "Nala", 11, 268, "dhira buddhi"),
 "mala": ("ಮಾಲಾ (ಸ್ರಕ್)", "Mala (Srak)", 11, 268, "bhogi sukhi"),
 "sarpa": ("ಸರ್ಪ", "Sarpa", 11, 268, "comfort_care mind_care"),
 "gada": ("ಗದಾ", "Gada", 13, 270, "dharmika dhani lobhi"),
 "shakata": ("ಶಕಟ", "Shakata", 13, 270, "health_care spouse_care money_care"),
 "vihaga": ("ವಿಹಗ (ಪಕ್ಷಿ)", "Vihaga (Pakshin)", 13, 270, "wander krodhi"),
 "shringataka": ("ಶೃಂಗಾಟಕ", "Shringataka", 13, 270, "sukhi_later"),
 "hala": ("ಹಲ", "Hala", 13, 270, "agri"),
 "kamala": ("ಕಮಲ", "Kamala", 14, 272, "kirti bhogi guni"),
 "vapi": ("ವಾಪೀ", "Vapi", 14, 272, "dhani lobhi"),
 "yupa": ("ಯೂಪ", "Yupa", 15, 273, "dani dharmika dhira"),
 "shara": ("ಶರ (ಇಷು)", "Shara (Ishu)", 15, 273, "nishthura authority_role"),
 "shakti": ("ಶಕ್ತಿ", "Shakti", 15, 273, "idle_care money_care comfort_care conduct_care"),
 "danda": ("ದಂಡ", "Danda", 15, 273, "servitude kin_care"),
 "nau": ("ನೌ", "Nau", 16, 274, "kirti kripana"),
 "kuta": ("ಕೂಟ", "Kuta", 16, 274, "conduct_care"),
 "chhatra": ("ಛತ್ರ", "Chhatra", 16, 274, "bandhu sukhi_later"),
 "chapa": ("ಚಾಪ (ಕಾರ್ಮುಕ)", "Chapa (Karmuka)", 16, 274, "parakrami early_late"),
 "ardhachandra": ("ಅರ್ಧಚಂದ್ರ", "Ardhachandra", 17, 275, "handsome authority_role"),
 "samudra": ("ಸಮುದ್ರ", "Samudra", 17, 275, "rajapriya bhogi"),
 "chakra": ("ಚಕ್ರ", "Chakra", 17, 275, "authority_role kirti"),
 "vallaki": ("ವೀಣಾ (ವಲ್ಲಕೀ)", "Veena (Vallaki)", 17, 275, "buddhi arts uddyami"),
 "dama": ("ದಾಮ", "Dama", 18, 276, "dani agri"),
 "pasha": ("ಪಾಶ", "Pasha", 18, 276, "dhani uddyami bandhu"),
 "kedara": ("ಕೇದಾರ", "Kedara", 18, 276, "agri bandhu"),
 "shula": ("ಶೂಲ", "Shula", 18, 276, "sahasi lobhi money_care"),
 "yuga": ("ಯುಗ", "Yuga", 19, 277, "money_care dharma_care"),
 "gola": ("ಗೋಳ", "Gola", 19, 277, "money_care idle_care wander judgement_care"),
}
H = lambda *a: frozenset(a)
AKRITI = [
 ("gada", H(1, 4)), ("gada", H(4, 7)), ("gada", H(7, 10)), ("gada", H(10, 1)),
 ("shakata", H(1, 7)), ("vihaga", H(4, 10)), ("shringataka", H(1, 5, 9)),
 ("hala", H(2, 6, 10)), ("hala", H(3, 7, 11)), ("hala", H(4, 8, 12)),
 ("kamala", H(1, 4, 7, 10)), ("vapi", H(2, 5, 8, 11)), ("vapi", H(3, 6, 9, 12)),
 ("yupa", H(1, 2, 3, 4)), ("shara", H(4, 5, 6, 7)), ("shakti", H(7, 8, 9, 10)), ("danda", H(10, 11, 12, 1)),
 ("nau", H(*range(1, 8))), ("kuta", H(*range(4, 11))),
 ("chhatra", H(7, 8, 9, 10, 11, 12, 1)), ("chapa", H(10, 11, 12, 1, 2, 3, 4)),
 ("samudra", H(2, 4, 6, 8, 10, 12)), ("chakra", H(1, 3, 5, 7, 9, 11)),
]
for s in (2, 3, 5, 6, 8, 9, 11, 12):   # seven consecutive houses not starting at a kendra
    AKRITI.append(("ardhachandra", H(*[(s - 1 + k) % 12 + 1 for k in range(7)])))
SANKHYA = {7: "vallaki", 6: "dama", 5: "pasha", 4: "kedara", 3: "shula", 2: "yuga", 1: "gola"}


def _find(lons, lagna):
    sg = {p: int(lons[p] // 30) % 12 for p in PL}
    hs = {p: (sg[p] - lagna) % 12 + 1 for p in PL}
    occ = frozenset(hs.values())
    hits = []
    for k, grp in AKRITI:
        if occ == grp and k not in hits:
            hits.append(k)
    if hits:
        return hits
    kend = {p: hs[p] in (1, 4, 7, 10) for p in PL}
    ben, mal = ("Mercury", "Jupiter", "Venus"), ("Sun", "Mars", "Saturn")
    if all(kend[p] for p in ben) and len({hs[p] for p in ben}) == 3 and not any(kend[p] for p in mal):
        return ["mala"]
    if all(kend[p] for p in mal) and len({hs[p] for p in mal}) == 3 and not any(kend[p] for p in ben):
        return ["sarpa"]
    signs = {sg[p] for p in PL}
    n = len(signs)
    if n <= 4:
        if all(s % 3 == 0 for s in signs):
            return ["gola" if n == 1 else "rajju"]
        if all(s % 3 == 1 for s in signs):
            return ["gola" if n == 1 else "musala"]
        if all(s % 3 == 2 for s in signs):
            return ["gola" if n == 1 else "nala"]
    return [SANKHYA[n]]


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    out = []
    for k in _find(lons, lagna):
        a, b, sl, pg, tg = Y[k]
        tl = tg.split()
        parts = [T[t][i] for t in tl if not t.endswith("_care")] + [T[t][i] for t in tl if t.endswith("_care")]
        out.append({"kind": "raja", "key": "nab_" + k,
                    "title": f"{'ನಾಭಸ ಯೋಗ' if kn else 'Nabhasa yoga'}: {a if kn else b}",
                    "text": " · ".join(parts),
                    "source": f"{'ಬೃಹಜ್ಜಾತಕ' if kn else 'Brihat Jataka'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
