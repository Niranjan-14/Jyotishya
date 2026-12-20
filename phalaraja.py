"""Yogas from Phaladeepika (Mantreswara; V. Subrahmanya Sastri's English translation, 1950).
Adhyaya VI sl.19-21, 26-34, 37-38, 70 (Pushkala, Lakshmi, Saraswati, Srikantha, Srinatha, Parivartana, Raja, Sankha,
reverse Duryoga) and Adhyaya VII sl.1-9, 18, 22, 24-29 (Raja yogas).  Only rules that can be checked from planet
positions alone are used; rules that need an exact degree, a family of standing to start with, or whose scan is
incomplete are left out.  Kingship is worded as authority or leadership, and every result is a tendency.
Lines on death, length of life and family loss are not used."""
import yogas as Y
from dashaphala import LORD, EXALT, DEBIL, FRIEND, KN as PKN
from bala import OWN
from chart import navamsa_rasi

SRC = ("ಫಲದೀಪಿಕಾ", "Phaladeepika")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
KEND = (1, 4, 7, 10)
KONA = (1, 5, 9)
DIG = {"Jupiter": 1, "Mercury": 1, "Sun": 10, "Mars": 10, "Saturn": 7, "Moon": 4, "Venus": 4}
AUTH = ("ಅಧಿಕಾರ ಮತ್ತು ನಾಯಕತ್ವ", "authority and leadership")

# (kn, en) results
R_RAJA = ("ಅಧಿಕಾರ, ಗೌರವ, ಧನ ಮತ್ತು ವಾಹನ ಸೌಕರ್ಯ; ಸಮಾಜದಲ್ಲಿ ಮುಂದಾಳು ಸ್ಥಾನ",
          "authority, honour, wealth and conveyances; a leading place in society")
R_LAKSHMI = ("ರೋಗರಹಿತ, ಧನವಂತ, ತೇಜಸ್ವಿ; ಪ್ರಜೆಗಳನ್ನು ರಕ್ಷಿಸುವ ಅಧಿಕಾರದ ಸ್ಥಾನ; ಲಕ್ಷ್ಮೀ ಕೃಪೆ",
             "free of disease, wealthy and brilliant; a place of authority that protects those under him; the grace of Lakshmi")
R_SARASWATI = ("ಅತಿ ಬುದ್ಧಿವಂತ; ನಾಟಕ, ಗದ್ಯ, ಪದ್ಯ, ಲೆಕ್ಕ ಮತ್ತು ಕಾವ್ಯಶಾಸ್ತ್ರದಲ್ಲಿ ಕುಶಲ; ಶಾಸ್ತ್ರ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ ಪ್ರವೀಣ; ಕೀರ್ತಿ ಮತ್ತು ಧನ; ಸತ್ಕಾರ",
               "highly intelligent; skilled in drama, prose, verse, accounts and poetics; able at expounding sacred texts; fame and wealth; honoured by the great")
R_SRIKANTHA = ("ಶಿವಭಕ್ತಿ, ನಿಯಮಬದ್ಧ ಆಚರಣೆ, ಉದಾರ ಸ್ವಭಾವ, ಸಜ್ಜನರಿಗೆ ಸಹಾಯ, ಇತರರ ಮತದ ಬಗ್ಗೆ ದ್ವೇಷವಿಲ್ಲದಿರುವುದು, ಬಲ",
               "devotion to Shiva, strict observance of rites, a generous nature, help to the good, freedom from malice toward others' beliefs, strength")
R_SRINATHA = ("ಧನವಂತ, ತೇಜಸ್ವಿ, ಹಾಸ್ಯಮಯ ಮಧುರ ಮಾತು; ವಿಷ್ಣುಭಕ್ತಿ ಮತ್ತು ಸಜ್ಜನ ಸಂಗ; ಉತ್ತಮ ಪತ್ನಿ ಮತ್ತು ಸಂತಾನ; ಎಲ್ಲರ ಪ್ರೀತಿ",
              "wealthy, bright, pleasant in humorous speech; devotion to Vishnu and good company; a good spouse and children; loved by all")
R_SANKHA = ("ಸಕಲ ಸುಖ ಭೋಗ, ಉತ್ತಮ ಸಹವಾಸ ಮತ್ತು ಸೌಕರ್ಯ", "enjoyment of every comfort, with pleasant company")
R_MAHA = ("ಶ್ರೀ ಕೃಪೆ, ಧನ, ಅಧಿಕಾರದ ಸ್ಥಾನ ಮತ್ತು ರಾಜನ ಮನ್ನಣೆ; ಚಿನ್ನದ ಆಭರಣ ಮತ್ತು ವಾಹನ",
          "the grace of Sri, wealth, a position of authority and recognition from the ruler; gold ornaments and vehicles")
R_KHALA = ("ಕೆಲವೊಮ್ಮೆ ಮಾರ್ಗ ತಪ್ಪುವ ಪ್ರವೃತ್ತಿ, ಕೆಲವೊಮ್ಮೆ ಮೃದು ಮಾತು; ಏರುಪೇರಿನ ಸಮೃದ್ಧಿ ಮತ್ತು ಕಷ್ಟ",
           "at times a lean to go astray, at other times gentle speech; prosperity that rises and falls with periods of hardship")
R_DAINYA = ("ಉದ್ಯಮಗಳಲ್ಲಿ ಅಡಚಣೆ, ವಿರೋಧಿಗಳಿಂದ ತೊಂದರೆ, ಕಠೋರ ಮಾತಿನ ಮತ್ತು ಅಸ್ಥಿರ ಮನಸ್ಸಿನ ಪ್ರವೃತ್ತಿ; ಮಾತು ಮತ್ತು ಕಾರ್ಯಗಳಲ್ಲಿ ಎಚ್ಚರ ಅಗತ್ಯ",
            "obstacles in undertakings, trouble from opponents, a lean to harsh speech and an unsteady mind; care is needed in speech and action")
R_VIPARITA = ("ಅಧಿಕಾರ, ಸೌಭಾಗ್ಯ, ಧನ, ಸುಖ ಮತ್ತು ಧರ್ಮಶೀಲ ಸ್ವಭಾವ", "authority, good fortune, wealth, happiness and a virtuous disposition")
R_DURYOGA = ("ಸ್ವಂತ ಶ್ರಮದ ಫಲ ಕಡಿಮೆ, ಸಮಾಜದಲ್ಲಿ ಗುರುತು ಕಡಿಮೆ, ಸ್ವಾರ್ಥದ ಪ್ರವೃತ್ತಿ ಮತ್ತು ಮನೆಯಿಂದ ದೂರ ಇರುವ ಸಂದರ್ಭಗಳು",
             "less reward for one's own effort, little public standing, a self-centred streak and spells away from home")


def _ord(n):
    return f"{n}th" if n > 3 else {1: "1st", 2: "2nd", 3: "3rd"}[n]


def compute(lons, lagna, retro, shad_rows, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    sg, hs = ch.sign, ch.house
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    out = []
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)

    def own_ex(p):
        return sg[p] in OWN[p] or EXALT.get(p) == sg[p]

    def friend_sign(p):
        lord = LORD[sg[p]]
        return own_ex(p) or lord in FRIEND[p][0]

    def good_pos(p):
        """Exalted, own or friendly sign."""
        return p in SEVEN and friend_sign(p)

    def lo(h):
        return ch.lord(h)

    def add(key, title, text, src, kind="raja"):
        out.append({"kind": kind, "key": key, "title": title[i], "text": text[i] if isinstance(text, tuple) else text,
                    "source": f"{SRC[i]} {src}"})

    def sref(adh, sl, pg):
        return f"{'ಅಧ್ಯಾಯ' if i == 0 else 'Adh.'} {adh}, {'ಶ್ಲೋ.' if i == 0 else 'sl.'} {sl}, {'ಪು.' if i == 0 else 'p.'} {pg}"

    # ---- Adhyaya VI ----
    # Pushkala (sl.19-20): lord of the Moon's sign joins the Lagna lord, sits in a kendra (or a friend's sign),
    # and a strong benefic aspects the Lagna.
    ml, ll = LORD[sg["Moon"]], lo(1)
    if ml != ll and ml in SEVEN and ll in SEVEN and sg[ml] == sg[ll] and (hs[ml] in KEND or LORD[sg[ml]] in FRIEND[ml][0]):
        if any(ch.aspects_house(b, 1) and ratio.get(b, 0) >= 1 for b in ("Jupiter", "Venus", "Mercury")):
            add("pushkala", ("ಪುಷ್ಕಲ ಯೋಗ", "Pushkala yoga"),
                ("ಧನ, ರಾಜನ ಮನ್ನಣೆ, ಕೀರ್ತಿ, ಆಭರಣ ಮತ್ತು ವಸ್ತ್ರ, ಮಧುರ ಮಾತು", "wealth, recognition from those in power, fame, fine ornaments and clothes, sweet speech"),
                sref("VI", 19, "55"))
    # Lakshmi (sl.21): 9th lord and Venus each in own or exalted sign that is a kendra or trikona.
    l9 = lo(9)
    if l9 != "Venus" and all(own_ex(p) and hs[p] in KEND + KONA for p in (l9, "Venus")):
        add("lakshmi", ("ಲಕ್ಷ್ಮೀ ಯೋಗ", "Lakshmi yoga"), R_LAKSHMI, sref("VI", 21, "55-56"))
    elif l9 == "Venus" and own_ex("Venus") and hs["Venus"] in KEND + KONA:
        add("lakshmi", ("ಲಕ್ಷ್ಮೀ ಯೋಗ", "Lakshmi yoga"), R_LAKSHMI, sref("VI", 21, "55-56"))
    # Saraswati (sl.26): Venus, Jupiter, Mercury in kendra, trikona or 2nd; Jupiter strong in own, exalted or friend's sign.
    if all(hs[p] in KEND + KONA + (2,) for p in ("Venus", "Jupiter", "Mercury")) and friend_sign("Jupiter") and ratio.get("Jupiter", 0) >= 1:
        add("saraswati", ("ಸರಸ್ವತೀ ಯೋಗ", "Saraswati yoga"), R_SARASWATI, sref("VI", 26, "56-57"))
    # Srikantha / Srinatha (sl.28)
    s1 = [lo(1), "Sun", "Moon"]
    if len(set(s1)) == 3 and all(hs[p] in KEND + KONA and good_pos(p) for p in s1):
        add("srikantha", ("ಶ್ರೀಕಂಠ ಯೋಗ", "Srikantha yoga"), R_SRIKANTHA, sref("VI", 28, "57"))
    s2 = ["Venus", lo(9), "Mercury"]
    if len(set(s2)) == 3 and all(hs[p] in KEND + KONA and good_pos(p) for p in s2):
        add("srinatha", ("ಶ್ರೀನಾಥ ಯೋಗ", "Srinatha yoga"), R_SRINATHA, sref("VI", 28, "57"))
    # Parivartana (sl.32-34)
    for a in range(1, 13):
        for b in range(a + 1, 13):
            la, lb = lo(a), lo(b)
            if la == lb or la not in SEVEN or lb not in SEVEN:
                continue
            if sg[la] == (lagna + b - 1) % 12 and sg[lb] == (lagna + a - 1) % 12:
                bad = {6, 8, 12} & {a, b}
                title = (f"{a}-{b}ನೇ ಭಾವಾಧಿಪತಿಗಳ ಪರಿವರ್ತನ", f"Exchange of the {_ord(a)} and {_ord(b)} lords")
                if bad:
                    add(f"pari_{a}_{b}", (title[0] + " (ದೈನ್ಯ)", title[1] + " (Dainya)"), R_DAINYA, sref("VI", 32, "59-61"), "care")
                elif 3 in (a, b):
                    add(f"pari_{a}_{b}", (title[0] + " (ಖಲ)", title[1] + " (Khala)"), R_KHALA, sref("VI", 32, "59-61"), "care")
                else:
                    add(f"pari_{a}_{b}", (title[0] + " (ಮಹಾ)", title[1] + " (Maha)"), R_MAHA, sref("VI", 32, "59-61"))
    # Raja yoga / Sankha (sl.37): lords of 9th and 10th joined in an auspicious house; lords of a kendra and a kona joined.
    def joined(x, y_):
        return x != y_ and x in SEVEN and y_ in SEVEN and sg[x] == sg[y_] and hs[x] not in (6, 8, 12)
    if joined(lo(9), lo(10)):
        add("raja_910", ("ರಾಜ ಯೋಗ (೯ ಮತ್ತು ೧೦ನೇ ಅಧಿಪತಿಗಳ ಯುತಿ)", "Raja yoga (9th and 10th lords joined)"), R_RAJA, sref("VI", 37, "62"))
    else:
        for k in (4, 7, 10):
            for t in (5, 9):
                if {k, t} == {9, 10}:
                    continue
                if joined(lo(k), lo(t)):
                    add(f"sankha_{k}_{t}", (f"ಶಂಖ ಯೋಗ ({k}ನೇ ಮತ್ತು {t}ನೇ ಅಧಿಪತಿಗಳು)", f"Sankha yoga ({_ord(k)} and {_ord(t)} lords joined)"),
                        R_SANKHA, sref("VI", 37, "62"))
    # Sl.70: lords of 6, 8, 12 strong in kendra/trikona and lords of 1, 4, 9, 10 weak (or combust) in 6/8/12 is Duryoga;
    # the reverse gives authority and good fortune.
    def strong(p):
        return ratio.get(p, 0) >= 1

    def weak(p):
        return ratio.get(p, 9) < 1
    dus = [lo(6), lo(8), lo(12)]
    good = [lo(1), lo(4), lo(9), lo(10)]
    if all(strong(p) and hs[p] in KEND + KONA for p in dus) and all(weak(p) and hs[p] in (6, 8, 12) for p in good):
        add("duryoga", ("ದುರ್ಯೋಗ", "Duryoga"), R_DURYOGA, sref("VI", 70, "71-72"), "care")
    if all(weak(p) and hs[p] in (6, 8, 12) for p in dus) and all(strong(p) and hs[p] in KEND + KONA for p in good):
        add("duryoga_rev", ("ವಿಪರೀತ ಯೋಗ (ದುರ್ಯೋಗದ ವಿರುದ್ಧ)", "Reverse of Duryoga"), R_VIPARITA, sref("VI", 70, "72"))

    # ---- Adhyaya VII ----
    n_own = [p for p in SEVEN if own_ex(p) and hs[p] in KEND]
    if len(n_own) >= 3:
        more = (" · ಐದು ಅಥವಾ ಹೆಚ್ಚು ಇರುವುದರಿಂದ ಸಾಮಾನ್ಯ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೂ ಅಧಿಕಾರ ಸ್ಥಾನ" if i == 0
                else " · with five or more, standing is reached even from an ordinary family") if len(n_own) >= 5 else ""
        add("vii_kendra3", ("ಕೇಂದ್ರದಲ್ಲಿ ಸ್ವ/ಉಚ್ಚ ಗ್ರಹಗಳು", "Planets in own or exalted signs in kendras"),
            (f"{', '.join(PKN[p] for p in n_own)} — " + AUTH[0] + more if i == 0 else f"{', '.join(n_own)} — " + AUTH[1] + more),
            sref("VII", 1, "72"))
    dg = [p for p in SEVEN if p != "Saturn" and hs[p] == DIG[p]] + (["Saturn"] if hs["Saturn"] == 7 else [])
    if len([p for p in dg if p != "Saturn"]) >= 4:
        add("vii_digbala", ("ದಿಗ್ಬಲ ಗ್ರಹಗಳು", "Planets with directional strength"),
            ((f"{', '.join(PKN[p] for p in dg)} ದಿಗ್ಬಲದಲ್ಲಿ — " + AUTH[0]) if i == 0 else (f"{', '.join(dg)} in directional strength — " + AUTH[1])),
            sref("VII", 4, "73"))
    nav = {p: navamsa_rasi(lons[p]) for p in SEVEN}
    varg = {p: nav[p] == sg[p] for p in SEVEN}
    asp_lagna = [p for p in SEVEN if p != "Moon" and ch.aspects_house(p, 1)]
    if varg["Moon"] and len(asp_lagna) >= 4:
        add("vii_moonvarg", ("ವರ್ಗೋತ್ತಮ ಚಂದ್ರ ಮತ್ತು ನಾಲ್ಕು ಗ್ರಹಗಳ ಲಗ್ನ ದೃಷ್ಟಿ", "Vargottama Moon with four planets aspecting the Lagna"),
            AUTH, sref("VII", 5, "73-74"))
    if lo(1) != lo(9) and hs[lo(1)] in KEND + (5,) and varg[lo(1)] and own_ex(lo(9)) and varg[lo(9)]:
        add("vii_varg69", ("ಲಗ್ನಾಧಿಪತಿ ಮತ್ತು ಭಾಗ್ಯಾಧಿಪತಿ ವರ್ಗೋತ್ತಮದಲ್ಲಿ", "Lagna lord and 9th lord in vargottama"),
            AUTH, sref("VII", 6, "74"))
    el = (lons["Moon"] - lons["Sun"]) % 360
    full = 150 <= el <= 210
    if full:
        strong_asp = [p for p in SEVEN if p != "Moon" and own_ex(p) and ch.aspects_house(p, hs["Moon"])]
        if strong_asp:
            add("vii_fullmoon_asp", ("ಪೂರ್ಣ ಚಂದ್ರನಿಗೆ ಬಲಿಷ್ಠ ಗ್ರಹದ ದೃಷ್ಟಿ", "Full Moon aspected by a planet in own or exalted sign"),
                AUTH, sref("VII", 7, "74"))
        if hs["Moon"] in (4, 7, 10):
            add("vii_fullmoon_kendra", ("ಕೇಂದ್ರದಲ್ಲಿ ಪೂರ್ಣ ಚಂದ್ರ", "Full Moon in a kendra"), AUTH, sref("VII", 7, "74"))
        if sg["Moon"] == EXALT["Moon"]:
            add("vii_fullmoon_ex", ("ಉಚ್ಚ ಪೂರ್ಣ ಚಂದ್ರ", "Full Moon in exaltation"), AUTH, sref("VII", 22, "79"))
    # Jupiter and Moon in kendras aspected by Venus, no planet debilitated (sl.18)
    if hs["Jupiter"] in KEND and hs["Moon"] in KEND and ch.aspects_house("Venus", hs["Jupiter"]) and ch.aspects_house("Venus", hs["Moon"]) \
            and not any(sg[p] == DEBIL[p] for p in SEVEN):
        add("vii_jm_venus", ("ಕೇಂದ್ರದಲ್ಲಿ ಗುರು ಮತ್ತು ಚಂದ್ರ, ಶುಕ್ರನ ದೃಷ್ಟಿ", "Jupiter and Moon in kendras, aspected by Venus"), AUTH, sref("VII", 18, "78"))
    # Four combinations (sl.24)
    four = []
    if hs["Mars"] == 2 and hs["Mercury"] == 2:
        four.append((("ಕುಜ ಮತ್ತು ಬುಧ ೨ನೇ ಭಾವದಲ್ಲಿ", "Mars and Mercury in the 2nd")))
    if hs["Sun"] == 4 and hs["Venus"] == 4:
        four.append((("ಸೂರ್ಯ ಮತ್ತು ಶುಕ್ರ ೪ನೇ ಭಾವದಲ್ಲಿ", "Sun and Venus in the 4th")))
    if hs["Mars"] == 10 and hs["Saturn"] == 11 and hs["Jupiter"] == 1:
        four.append((("ಕುಜ ೧೦ರಲ್ಲಿ, ಶನಿ ೧೧ರಲ್ಲಿ, ಗುರು ಲಗ್ನದಲ್ಲಿ", "Mars in the 10th, Saturn in the 11th, Jupiter in the Lagna")))
    for k, (a, b) in enumerate(four):
        add(f"vii_four{k}", (a, b), AUTH, sref("VII", 24, "80"))
    # Sl.25: Jupiter rules the 2nd, 5th or 11th and exactly one lord of the 11th, 5th, 2nd is in a kendra from the Moon
    lords = [lo(11), lo(5), lo(2)]
    jl = "Jupiter" in lords
    if jl:
        kn_ = {p for p in lords if (hs[p] - hs["Moon"]) % 12 + 1 in KEND}
        if len(kn_) == 1:
            add("vii_25", ("೨, ೫, ೧೧ನೇ ಅಧಿಪತಿಗಳಲ್ಲಿ ಒಬ್ಬರು ಚಂದ್ರನಿಂದ ಕೇಂದ್ರದಲ್ಲಿ", "One of the 2nd, 5th and 11th lords in a kendra from the Moon"),
                AUTH, sref("VII", 25, "80"))
    # Debilitated planets (sl.26-29), Neecha-bhanga
    for p in SEVEN:
        if sg[p] != DEBIL[p]:
            continue
        dl, el_ = LORD[sg[p]], LORD[EXALT[p]]
        mm = (hs[el_] - hs[dl]) % 12 + 1 in (4, 7, 10) if dl != el_ else False
        asp = ch.aspects_house(dl, hs[p]) if dl != p else False
        kmoon = lambda q: (sg[q] - sg["Moon"]) % 12 + 1 in KEND
        kend = any(q in SEVEN and q != p and (hs[q] in KEND or kmoon(q)) for q in (dl, el_))
        if mm:
            how = ("ನೀಚ ರಾಶಿಯ ಅಧಿಪತಿ ಮತ್ತು ಉಚ್ಚ ರಾಶಿಯ ಅಧಿಪತಿ ಪರಸ್ಪರ ಕೇಂದ್ರದಲ್ಲಿ", "the lords of its debilitation and exaltation signs are in mutual kendras")
            stronger = True
        elif asp:
            how = ("ನೀಚ ರಾಶಿಯ ಅಧಿಪತಿಯ ದೃಷ್ಟಿ", "aspect of the lord of its sign")
            stronger = hs[p] not in (6, 8, 12)
        elif kend:
            how = ("ನೀಚ ಅಥವಾ ಉಚ್ಚ ರಾಶಿಯ ಅಧಿಪತಿ ಲಗ್ನ ಅಥವಾ ಚಂದ್ರನಿಂದ ಕೇಂದ್ರದಲ್ಲಿ", "the lord of its debilitation or exaltation sign is in a kendra from the Lagna or Moon")
            stronger = True
        else:
            continue
        txt = ((f"{PKN[p]} ನೀಚದಲ್ಲಿ, ಆದರೆ {how[0]}; ಅಧಿಕಾರ, ಗೌರವ ಮತ್ತು ಧನ ನೀಡುವ ಯೋಗ" if i == 0 else
                f"{p} is debilitated, but {how[1]}; this gives authority, honour and wealth"))
        if not stronger and i == 1:
            txt += " (less strong as the planet is in the 6th, 8th or 12th)"
        if not stronger and i == 0:
            txt += " (ಗ್ರಹ ೬, ೮ ಅಥವಾ ೧೨ರಲ್ಲಿರುವುದರಿಂದ ಬಲ ಕಡಿಮೆ)"
        add(f"vii_nb_{p}", (f"{PKN[p]} ನೀಚಭಂಗ ಯೋಗ", f"{p} Neecha-bhanga yoga"), txt, sref("VII", 26, "80-81"))
    return out
