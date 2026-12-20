"""Raja yogas from Saravali (Kalyana Varma; R. Santhanam's English translation, Ranjan Publications, Vol. 2), ch. 35.
Only rules that can be read from the chart alone are used: dignity, vargottama, full Moon, aspects, kendra positions and
a few exact placements.  Kingship is worded as authority and high standing, as the translator's own note says the word
is to be read today.  Rules that need an exact degree, a nakshatra, a birth-time of day or an unclear reading are left out.
Every item is a tendency, shown with the verse number."""
import yogas as Y
from dashaphala import LORD, EXALT, DEBIL, FRIEND, MOOLA, COMBUST, KN as PKN
from bala import OWN
from chart import navamsa_rasi
import names

SRC = ("ಸಾರಾವಳಿ", "Saravali")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = ("Mercury", "Jupiter", "Venus")
MAL = ("Sun", "Mars", "Saturn")
KEND = (1, 4, 7, 10)
WATER = (3, 7, 11)
R_STD = ("ಅಧಿಕಾರ, ಧನ ಮತ್ತು ಸಮಾಜದಲ್ಲಿ ಉನ್ನತ ಸ್ಥಾನ ನೀಡುವ ರಾಜಯೋಗ", "a Raja yoga: a tendency to authority, wealth and high standing")
R_ORD = ("ಸಾಮಾನ್ಯ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೂ ಅಧಿಕಾರ, ಧನ ಮತ್ತು ಉನ್ನತ ಸ್ಥಾನ ನೀಡುವ ರಾಜಯೋಗ",
         "a Raja yoga: authority, wealth and high standing even from an ordinary family")
R_MIN = ("ಅರಸನ ಸಲಹೆಗಾರ ಅಥವಾ ಮಂತ್ರಿಯ ಸ್ಥಾನ ನೀಡುವ ಪ್ರವೃತ್ತಿ", "a tendency to the post of an adviser or minister")


def compute(lons, lagna, lagdeg, shad_rows, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    sg, hs = ch.sign, ch.house
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    nav = {p: navamsa_rasi(lons[p]) for p in SEVEN}
    vg = {p: nav[p] == sg[p] for p in SEVEN}
    lnav = navamsa_rasi(lagna * 30 + lagdeg)
    lvg = lnav == lagna
    el = (lons["Moon"] - lons["Sun"]) % 360
    full = 150 <= el <= 210
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)

    strong = lambda p: ratio.get(p, 0) >= 1
    exalt = lambda p: sg[p] == EXALT[p]
    own = lambda p: sg[p] in OWN[p]
    mool = lambda p: p in MOOLA and sg[p] == MOOLA[p][0]
    fsign = lambda p: LORD[sg[p]] in FRIEND[p][0]
    good_sign = lambda p: exalt(p) or own(p) or fsign(p)
    def combust(p):
        if p == "Sun" or p not in COMBUST:
            return False
        d = abs((lons[p] - lons["Sun"] + 180) % 360 - 180)
        return d < COMBUST[p]
    deb = lambda p: sg[p] == DEBIL[p]
    asp = lambda a, b: a != b and ch.aspects_house(a, hs[b])
    aspl = lambda a: a in SEVEN and ch.aspects_house(a, 1)
    fr = lambda a, b: b in FRIEND[a][0]
    lo = lambda h: ch.lord(h)
    ml = LORD[sg["Moon"]]
    kendra_planets = lambda: [p for p in SEVEN if hs[p] in KEND]
    no_mal_kendra = lambda: not any(hs[p] in KEND for p in MAL)
    nodeb = lambda: not any(deb(p) for p in SEVEN)
    fr_aspect = lambda p: any(asp(q, p) and fr(p, q) for q in SEVEN if q != p)
    ben_aspect = lambda p, h=None: any(asp(q, p) for q in BEN if q != p)
    own_nav = lambda p: nav[p] in OWN[p] or nav[p] == EXALT[p] or LORD[nav[p]] in FRIEND[p][0]

    rules = []

    def R(sl, kn, en, f, res=R_STD, pg=None):
        rules.append((sl, kn, en, f, res))

    # --- general rules ---
    n_ex = [p for p in SEVEN if strong(p) and (exalt(p) or mool(p))]
    R(2, "ಬಲವಾದ ಗ್ರಹಗಳು ಉಚ್ಚ ಅಥವಾ ಮೂಲತ್ರಿಕೋಣದಲ್ಲಿ (ಮೂರು ಅಥವಾ ಹೆಚ್ಚು)", "Three or more strong planets in exaltation or Moolatrikona",
      lambda: len(n_ex) >= 3, ("ಧನ ಮತ್ತು ಸಮೃದ್ಧಿ ನೀಡುವ ಯೋಗ", "a yoga of wealth and affluence"))
    R(2, "ಬಲವಾದ ಗ್ರಹಗಳು ಉಚ್ಚ ಅಥವಾ ಮೂಲತ್ರಿಕೋಣದಲ್ಲಿ (ಐದು ಅಥವಾ ಹೆಚ್ಚು)", "Five or more strong planets in exaltation or Moolatrikona",
      lambda: len(n_ex) >= 5, R_ORD)
    R(6, "ವರ್ಗೋತ್ತಮ ಲಗ್ನಕ್ಕೆ ಚಂದ್ರನ ಹೊರತಾಗಿ ಐದು ಅಥವಾ ಹೆಚ್ಚು ಗ್ರಹಗಳ ದೃಷ್ಟಿ", "Vargottama Lagna aspected by five or more planets other than the Moon",
      lambda: lvg and len([p for p in SEVEN if p != "Moon" and aspl(p)]) >= 5, R_ORD)
    R(6, "ವರ್ಗೋತ್ತಮ ಚಂದ್ರನಿಗೆ ಉಳಿದ ಐದು ಅಥವಾ ಹೆಚ್ಚು ಗ್ರಹಗಳ ದೃಷ್ಟಿ", "Vargottama Moon aspected by five or more of the other planets",
      lambda: vg["Moon"] and len([p for p in SEVEN if p != "Moon" and asp(p, "Moon")]) >= 5, R_ORD)
    R(15, "ಉಚ್ಚ ಸೂರ್ಯ ಚಂದ್ರನೊಂದಿಗೆ ಲಗ್ನದಲ್ಲಿ", "Exalted Sun in the Lagna with the Moon",
      lambda: exalt("Sun") and hs["Sun"] == 1 and sg["Moon"] == sg["Sun"])
    R(26, "ಚಂದ್ರ ೪ನೇ ಭಾವದಲ್ಲಿ ಜಲರಾಶಿಯ ನವಾಂಶದಲ್ಲಿ, ಲಗ್ನದಲ್ಲಿ ಸ್ವರಾಶಿಯಲ್ಲಿ ಶುಭಗ್ರಹ, ಕೇಂದ್ರದಲ್ಲಿ ಪಾಪಗ್ರಹರಿಲ್ಲ",
      "Moon in the 4th in a watery navamsa, a benefic in its own sign in the Lagna, no malefic in a kendra",
      lambda: hs["Moon"] == 4 and nav["Moon"] in WATER and full and any(hs[p] == 1 and own(p) for p in BEN) and no_mal_kendra())
    R(27, "ಪೂರ್ಣ ಚಂದ್ರನಿಗೆ ಶುಕ್ರ, ಗುರು, ಬುಧರ ದೃಷ್ಟಿ; ದ್ವಿಸ್ವಭಾವ ವರ್ಗೋತ್ತಮ ಲಗ್ನ; ಲಗ್ನಾಧಿಪತಿ ಬಲಿಷ್ಠ",
      "Full Moon aspected by Venus, Jupiter and Mercury; a dual, vargottama Lagna; a strong Lagna lord",
      lambda: full and all(asp(p, "Moon") for p in BEN) and lagna in (2, 5, 8, 11) and lvg and strong(lo(1))) 
    n28 = [p for p in BEN if vg[p] and hs[p] in KEND and not combust(p) and strong(p) and not any(sg[m] == sg[p] for m in MAL)]
    R(28, "ಮೂರು ಅಥವಾ ನಾಲ್ಕು ಶುಭಗ್ರಹರು ಕೇಂದ್ರದಲ್ಲಿ ವರ್ಗೋತ್ತಮದಲ್ಲಿ, ಅಸ್ತರಲ್ಲದೆ ಬಲವಾಗಿ", "Three benefics in kendras in vargottama, uncombust, strong and free of malefic company",
      lambda: len(n28) >= 3, R_ORD)
    R(29, "ಒಬ್ಬ ಶುಭಗ್ರಹ ವರ್ಗೋತ್ತಮದಲ್ಲಿ ಬಲವಾಗಿ, ಮಿತ್ರಗ್ರಹದ ದೃಷ್ಟಿಯೊಂದಿಗೆ", "A strong benefic in vargottama aspected by a friendly planet",
      lambda: any(vg[p] and strong(p) and fr_aspect(p) for p in BEN))
    R(31, "ಚಂದ್ರನ ರಾಶ್ಯಧಿಪತಿ ಚಂದ್ರನಿಂದ ೩, ೬, ೧೦ ಅಥವಾ ೧೧ರಲ್ಲಿ; ಪಾಪಗ್ರಹರು ದುರ್ಬಲ; ಕೇಂದ್ರಗಳಲ್ಲಿ ಶುಭರಾಶಿಯ ಶುಭಗ್ರಹರು",
      "Lord of the Moon's sign in the 3rd, 6th, 10th or 11th from the Moon; weak malefics; benefics in kendras in benefic signs",
      lambda: (hs[ml] - hs["Moon"]) % 12 + 1 in (3, 6, 10, 11) and not any(strong(p) for p in MAL) and
      any(hs[p] in KEND and LORD[sg[p]] in BEN for p in BEN))
    R(34, "ಲಗ್ನಾಧಿಪತಿ ಮತ್ತು ಚಂದ್ರರಾಶ್ಯಧಿಪತಿ ಕೇಂದ್ರದಲ್ಲಿ ಒಟ್ಟಿಗೆ, ಶುಭ ಮಿತ್ರ ಗ್ರಹಗಳ ದೃಷ್ಟಿ, ಪಾಪ ದೃಷ್ಟಿ ಇಲ್ಲ",
      "Lagna lord and the lord of the Moon's sign together in a kendra, aspected by benefic friends and not by malefics",
      lambda: lo(1) != ml and sg[lo(1)] == sg[ml] and hs[ml] in KEND and any(asp(b, ml) and fr(ml, b) for b in BEN) and
      not any(asp(m, ml) for m in MAL))
    R(34, "ಚಂದ್ರ ಲಗ್ನದಲ್ಲಿ, ಲಗ್ನಾಧಿಪತಿ ೯ನೇ ಭಾವದಲ್ಲಿ", "Moon in the Lagna with the Lagna lord in the 9th", lambda: hs["Moon"] == 1 and hs[lo(1)] == 9)
    exl = [p for p in SEVEN if EXALT[p] == lagna]
    R(35, "ಲಗ್ನ ರಾಶಿ ಒಂದು ಗ್ರಹದ ಉಚ್ಚರಾಶಿ; ಆ ಗ್ರಹಕ್ಕೆ ಕೇಂದ್ರದಿಂದ ಶುಭ ದೃಷ್ಟಿ; ಅದು ಸ್ವ/ಮಿತ್ರ/ಉಚ್ಚ ನವಾಂಶದಲ್ಲಿ",
      "The Lagna is a planet's exaltation sign; that planet is aspected by a benefic from a kendra and sits in a good navamsa",
      lambda: any(own_nav(p) and any(asp(b, p) and hs[b] in KEND for b in BEN if b != p) for p in exl))
    R(37, "ಎಲ್ಲ ಗ್ರಹಗಳು ವರ್ಗೋತ್ತಮದಲ್ಲಿ", "All seven planets in vargottama", lambda: all(vg[p] for p in SEVEN), R_ORD)
    R(38, "ಲಗ್ನಾಧಿಪತಿ ಕೇಂದ್ರದಲ್ಲಿ ಮಿತ್ರ ದೃಷ್ಟಿಯೊಂದಿಗೆ, ಲಗ್ನದಲ್ಲಿ ಶುಭಗ್ರಹ", "Lagna lord in a kendra with a friend's aspect and a benefic in the Lagna",
      lambda: hs[lo(1)] in KEND and fr_aspect(lo(1)) and any(hs[p] == 1 for p in BEN))
    R(40, "ಎಲ್ಲ ಗ್ರಹಗಳು ಸ್ವ ಅಥವಾ ಮಿತ್ರರಾಶಿಯಲ್ಲಿ, ಮಿತ್ರ ದೃಷ್ಟಿ, ಪೂರ್ಣ ಚಂದ್ರ", "All planets in own or friendly signs with friendly aspects and a full Moon",
      lambda: full and all(good_sign(p) for p in SEVEN) and all(fr_aspect(p) for p in SEVEN if p != "Sun"))
    R(41, "ಪೂರ್ಣ ಚಂದ್ರ ಉಚ್ಚದಲ್ಲಿ ವರ್ಗೋತ್ತಮ, ಶುಭ ದೃಷ್ಟಿ, ಕೇಂದ್ರದಲ್ಲಿ ಬಲವಾದ ಪಾಪಗ್ರಹರಿಲ್ಲ", "Full Moon exalted and vargottama, aspected by a benefic, no strong malefic in a kendra",
      lambda: full and exalt("Moon") and vg["Moon"] and ben_aspect("Moon") and not any(strong(p) and hs[p] in KEND for p in MAL))
    R(42, "ಲಗ್ನಾಧಿಪತಿ ಮತ್ತು ಚಂದ್ರರಾಶ್ಯಧಿಪತಿ ಬಲವಾಗಿ ಕೇಂದ್ರದಲ್ಲಿ; ಚಂದ್ರ ತ್ರಿಕೋಣದ ಜಲರಾಶಿಯಲ್ಲಿ", "Lagna lord and Moon-sign lord strong together in a kendra; Moon in a watery sign that is a trine",
      lambda: lo(1) != ml and sg[lo(1)] == sg[ml] and hs[ml] in KEND and strong(ml) and strong(lo(1)) and hs["Moon"] in (5, 9) and sg["Moon"] in WATER)
    R(46, "ಪೂರ್ಣ ಚಂದ್ರ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ; ಕೇಂದ್ರದಲ್ಲಿ ಗುರು ಶುಕ್ರನ ದೃಷ್ಟಿಯಲ್ಲಿ; ಸೂರ್ಯ ಸ್ವರಾಶಿಯ ಲಗ್ನದಲ್ಲಿ",
      "Full Moon exalted or in own sign; Jupiter in a kendra aspected by Venus; the Sun in its own sign in the Lagna",
      lambda: full and (exalt("Moon") or own("Moon")) and hs["Jupiter"] in KEND and asp("Venus", "Jupiter") and hs["Sun"] == 1 and own("Sun"))
    R(54, "ಪೂರ್ಣ ಚಂದ್ರ ೩, ೬, ೧೦ ಅಥವಾ ೧೧ರಲ್ಲಿ, ಗುರುವಿನ ದೃಷ್ಟಿ ಮಾತ್ರ; ಚಂದ್ರಾಧಿಪತಿ ೭ ಅಥವಾ ೧೦ರಲ್ಲಿ",
      "Full Moon in the 3rd, 6th, 10th or 11th aspected only by Jupiter; its dispositor in the 7th or 10th",
      lambda: full and hs["Moon"] in (3, 6, 10, 11) and asp("Jupiter", "Moon") and
      not any(asp(p, "Moon") for p in SEVEN if p not in ("Jupiter", "Moon")) and hs[ml] in (7, 10))
    R(56, "ಪೂರ್ಣ ಚಂದ್ರ ಸಿಂಹ ನವಾಂಶದಲ್ಲಿ; ಶುಭಗ್ರಹರು ಪಾಪ ಸಂಬಂಧವಿಲ್ಲದೆ ಕೇಂದ್ರದಲ್ಲಿ", "Full Moon in a Leo navamsa; benefics in kendras free of malefic links",
      lambda: full and nav["Moon"] == 4 and all(hs[p] in KEND and not any(sg[m] == sg[p] for m in MAL) for p in BEN))
    R(60, "ಚಂದ್ರ ಜಲರಾಶಿ ಅಥವಾ ಜಲ ನವಾಂಶದಲ್ಲಿ; ಲಗ್ನದಲ್ಲಿ ಸ್ವಾಂಶದ ಶುಭಗ್ರಹ; ಕೇಂದ್ರದಲ್ಲಿ ಪಾಪಗ್ರಹರಿಲ್ಲ",
      "Moon in a watery sign or navamsa; a benefic in its own navamsa in the Lagna; no malefic in a kendra",
      lambda: (sg["Moon"] in WATER or nav["Moon"] in WATER) and any(hs[p] == 1 and nav[p] in OWN[p] for p in BEN) and no_mal_kendra())
    R(61, "ವರ್ಗೋತ್ತಮದಲ್ಲಿ ಪೂರ್ಣ ಚಂದ್ರ", "Full Moon in vargottama", lambda: full and vg["Moon"])
    R(64, "ವೃಷಭದಲ್ಲಿ ಚಂದ್ರನಿಗೆ ಗುರುವಿನ ದೃಷ್ಟಿ", "Moon in Vrishabha aspected by Jupiter", lambda: sg["Moon"] == 1 and asp("Jupiter", "Moon"), R_ORD)
    R(65, "ಉಚ್ಚ, ಮೂಲತ್ರಿಕೋಣ ಅಥವಾ ಸ್ವರಾಶಿಯ ಗ್ರಹದ ದೃಷ್ಟಿ ಚಂದ್ರನಿಗೆ", "Moon aspected by a planet in its exaltation, Moolatrikona or own sign",
      lambda: any(asp(p, "Moon") and (exalt(p) or mool(p) or own(p)) for p in SEVEN if p != "Moon"), R_ORD)
    R(66, "ಚಂದ್ರ ಕರ್ಕಾಟಕದಲ್ಲಿ ಸ್ವದ್ರೇಕ್ಕಾಣದಲ್ಲಿ", "Moon in its own sign and own decanate",
      lambda: sg["Moon"] == 3 and int((lons["Moon"] % 30) // 10) == 0)
    R(67, "ಸೂರ್ಯ ಸ್ವನವಾಂಶದಲ್ಲಿ, ಚಂದ್ರ ಕರ್ಕಾಟಕದಲ್ಲಿ", "Sun in its own navamsa with the Moon in Karka", lambda: nav["Sun"] == 4 and sg["Moon"] == 3)
    R(68, "ಶನಿ ಲಗ್ನದಲ್ಲಿ, ಗುರು ೭ನೇ ಭಾವದಲ್ಲಿ, ಒಬ್ಬರಿಗೆ ಶುಕ್ರನ ದೃಷ್ಟಿ", "Saturn in the Lagna and Jupiter in the 7th, one aspected by Venus",
      lambda: hs["Saturn"] == 1 and hs["Jupiter"] == 7 and (asp("Venus", "Saturn") or asp("Venus", "Jupiter")), R_ORD)
    R(69, "ಶುಕ್ರ ಗುರುವಿನ ರಾಶಿಯ ಲಗ್ನದಲ್ಲಿ ಗುರುವಿನ ದೃಷ್ಟಿಯೊಂದಿಗೆ; ಬುಧ ಉಚ್ಚದಲ್ಲಿ", "Venus in the Lagna in a sign of Jupiter, aspected by Jupiter, with Mercury exalted",
      lambda: hs["Venus"] == 1 and lagna in (8, 11) and asp("Jupiter", "Venus") and exalt("Mercury"))
    n74 = [p for p in ("Mercury", "Jupiter", "Venus", "Moon") if hs[p] == 9 and strong(p) and fr_aspect(p)]
    R(74, "ಬುಧ, ಗುರು, ಶುಕ್ರ ಅಥವಾ ಚಂದ್ರ ೯ನೇ ಭಾವದಲ್ಲಿ ಬಲವಾಗಿ, ಮಿತ್ರ ದೃಷ್ಟಿಯೊಂದಿಗೆ", "Mercury, Jupiter, Venus or the Moon strong in the 9th with a friend's aspect",
      lambda: bool(n74), ("ಉತ್ತಮ ಗುಣ, ಧರ್ಮನಿಷ್ಠೆ ಮತ್ತು ಉನ್ನತ ಸ್ಥಾನ ನೀಡುವ ರಾಜಯೋಗ", "a Raja yoga: noble qualities, devotion to dharma and high standing"))
    R(77, "ಚಂದ್ರ ೩ ಅಥವಾ ೧೦ನೇ ಭಾವದಲ್ಲಿ, ಗುರು ಉಚ್ಚದಲ್ಲಿ", "Moon in the 3rd or 10th with Jupiter exalted", lambda: hs["Moon"] in (3, 10) and exalt("Jupiter"))
    R(78, "ಗುರು ಉಚ್ಚದಲ್ಲಿ ಕೇಂದ್ರದಲ್ಲಿ, ಶುಕ್ರ ೧೦ನೇ ಭಾವದಲ್ಲಿ", "Jupiter exalted in a kendra with Venus in the 10th", lambda: exalt("Jupiter") and hs["Jupiter"] in KEND and hs["Venus"] == 10)
    R(81, "೭ನೇ ಭಾವದಲ್ಲಿ ಮಿತ್ರ ನವಾಂಶದ ಶುಭಗ್ರಹ ಮಿತ್ರ ದೃಷ್ಟಿಯೊಂದಿಗೆ; ಕುಜ ಉಚ್ಚದಲ್ಲಿ",
      "A benefic in the 7th in a friendly navamsa with a friend's aspect, and Mars exalted",
      lambda: exalt("Mars") and any(hs[p] == 7 and own_nav(p) and fr_aspect(p) for p in BEN), R_ORD)
    R(84, "ವೃಷಭ ಲಗ್ನದಲ್ಲಿ ಪೂರ್ಣ ಚಂದ್ರ; ತುಲೆಯಲ್ಲಿ ಶುಕ್ರನ ದೃಷ್ಟಿ; ಬುಧ ೪ನೇ ಭಾವದಲ್ಲಿ", "Full Moon in a Vrishabha Lagna aspected by Venus in Tula, with Mercury in the 4th",
      lambda: full and lagna == 1 and hs["Moon"] == 1 and sg["Venus"] == 6 and hs["Mercury"] == 4, R_ORD)
    R(85, "ಕುಜ ಉಚ್ಚದಲ್ಲಿ; ಸೂರ್ಯ, ಚಂದ್ರ, ಗುರುವಿನ ದೃಷ್ಟಿ", "Mars exalted and aspected by the Sun, Moon and Jupiter",
      lambda: exalt("Mars") and all(asp(p, "Mars") for p in ("Sun", "Moon", "Jupiter")), R_ORD)
    R(88, "ಚಂದ್ರ ಕರ್ಕಾಟಕದಲ್ಲಿ ೪ನೇ ಭಾವದಲ್ಲಿ; ಬುಧ ಲಗ್ನದಲ್ಲಿ, ಗುರು ೭ರಲ್ಲಿ, ಶುಕ್ರ ೧೦ರಲ್ಲಿ", "Moon in Karka in the 4th with Mercury in the Lagna, Jupiter in the 7th and Venus in the 10th",
      lambda: hs["Moon"] == 4 and sg["Moon"] == 3 and hs["Mercury"] == 1 and hs["Jupiter"] == 7 and hs["Venus"] == 10)
    R(89, "ಚಕ್ರ ಯೋಗ: ಎಲ್ಲ ಗ್ರಹಗಳು ೧, ೩, ೫, ೭, ೯, ೧೧ನೇ ಭಾವಗಳಲ್ಲಿ", "Chakra yoga: all planets in the 1st, 3rd, 5th, 7th, 9th and 11th houses",
      lambda: all(hs[p] % 2 == 1 for p in SEVEN))
    R(91, "ಎಲ್ಲ ಗ್ರಹಗಳು ಮೊದಲ ಆರು ಭಾವಗಳಲ್ಲಿ", "All planets in the first six houses", lambda: all(hs[p] <= 6 for p in SEVEN))
    R(91, "ಎಲ್ಲ ಗ್ರಹಗಳು ಕೇವಲ ನಾಲ್ಕು ಭಾವಗಳಲ್ಲಿ", "All planets in only four houses", lambda: len({hs[p] for p in SEVEN}) <= 4, R_MIN)
    R(93, "ನಗರ ಯೋಗ: ಎಲ್ಲ ಗ್ರಹಗಳು ೧, ೪, ೭, ೧೦ನೇ ಭಾವಗಳಲ್ಲಿ", "Nagara yoga: all planets in the 1st, 4th, 7th and 10th", lambda: all(hs[p] in KEND for p in SEVEN))
    R(94, "ಶುಭಗ್ರಹರು ೧, ೪, ೭ರಲ್ಲಿ; ಕುಜ, ಸೂರ್ಯ, ಶನಿ ೩, ೬, ೧೧ರಲ್ಲಿ (ಯವನರ ಮತ)", "Benefics in the 1st, 4th, 7th and Mars, Sun, Saturn in the 3rd, 6th, 11th (the Yavanas' view)",
      lambda: all(hs[p] in (1, 4, 7) for p in BEN) and all(hs[p] in (3, 6, 11) for p in MAL))
    R(95, "ಕಲಶ ಯೋಗ: ಶುಭಗ್ರಹರು ೯ ಮತ್ತು ೧೧ನೇ ಭಾವಗಳಲ್ಲಿ", "Kalasa yoga: the benefics in the 9th and 11th houses",
      lambda: all(hs[p] in (9, 11) for p in BEN) and {hs[p] for p in BEN} == {9, 11})
    cnt = {h: len(ch.occ(h)) for h in range(1, 13)}
    R(96, "ಕುಂಭ ಯೋಗ: ೩, ೫, ೧೧ರಲ್ಲಿ ತಲಾ ಒಂದು ಗ್ರಹ; ೬ ಮತ್ತು ೭ರಲ್ಲಿ ತಲಾ ಎರಡು", "Kumbha yoga: one planet each in the 3rd, 5th, 11th and two each in the 6th and 7th",
      lambda: all(len([p for p in SEVEN if hs[p] == h]) == 1 for h in (3, 5, 11)) and all(len([p for p in SEVEN if hs[p] == h]) == 2 for h in (6, 7)))
    R(121, "ಗುರು ಮತ್ತು ಶುಕ್ರ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ, ಒಬ್ಬರು ಕೇಂದ್ರ, ೯, ೨ ಅಥವಾ ೧೧ರಲ್ಲಿ", "Jupiter and Venus in exaltation or own sign, one of them in a kendra, the 9th, 2nd or 11th",
      lambda: all(exalt(p) or own(p) for p in ("Jupiter", "Venus")) and any(hs[p] in KEND + (9, 2, 11) for p in ("Jupiter", "Venus")))
    R(122, "ದಿಕ್, ಸ್ಥಾನ ಮತ್ತು ಕಾಲ ಬಲವುಳ್ಳ ಶುಭಗ್ರಹ ಕೇಂದ್ರದಲ್ಲಿ, ಪಾಪ ದೃಷ್ಟಿ ಅಥವಾ ಯುತಿ ಇಲ್ಲ", "A strong benefic in a kendra with no malefic aspect or conjunction",
      lambda: any(hs[p] in KEND and strong(p) and not any(asp(m, p) or sg[m] == sg[p] for m in MAL) for p in BEN))
    R(125, "ಗುರು ಮತ್ತು ಶುಕ್ರ ೨ನೇ ಭಾವದಲ್ಲಿ ಒಟ್ಟಿಗೆ", "Jupiter and Venus together in the 2nd house", lambda: hs["Jupiter"] == 2 and hs["Venus"] == 2)
    R(131, "ಗುರು ಲಗ್ನದಲ್ಲಿ; ಚಂದ್ರ ೧೧ರಲ್ಲಿ ಬುಧನ ದೃಷ್ಟಿಯೊಂದಿಗೆ; ಸೂರ್ಯ ಚಂದ್ರನಿಂದ ೨ನೇ ಭಾವದಲ್ಲಿ, ಕುಜನ ದೃಷ್ಟಿ ಇಲ್ಲ",
      "Jupiter in the Lagna; the Moon in the 11th aspected by Mercury; the Sun in the 2nd from the Moon, unaspected by Mars",
      lambda: hs["Jupiter"] == 1 and hs["Moon"] == 11 and asp("Mercury", "Moon") and (hs["Sun"] - hs["Moon"]) % 12 + 1 == 2 and not asp("Mars", "Sun"))
    R(137, "ಕುಜ ಲಗ್ನದಲ್ಲಿ ಉಚ್ಚದಲ್ಲಿ; ಶನಿ ೯ರಲ್ಲಿ, ಸೂರ್ಯ ಚಂದ್ರರು ೭ರಲ್ಲಿ", "Mars exalted in the Lagna, Saturn in the 9th and the Sun and Moon in the 7th",
      lambda: exalt("Mars") and hs["Mars"] == 1 and hs["Saturn"] == 9 and hs["Sun"] == 7 and hs["Moon"] == 7,
      ("ಅಧಿಕಾರ ನೀಡುವ ಯೋಗ; ಮನಸ್ಸು ಚಂಚಲವಾಗುವ ಪ್ರವೃತ್ತಿ", "a yoga of authority, with a lean to a restless mind"))
    R(153, "ಚಂದ್ರ ಮತ್ತು ಶನಿ ಕೇಂದ್ರದಲ್ಲಿ ಒಟ್ಟಿಗೆ", "Moon and Saturn together in a kendra", lambda: sg["Moon"] == sg["Saturn"] and hs["Moon"] in KEND)
    R(154, "೨ನೇ ಭಾವದಲ್ಲಿ ಶುಕ್ರ, ಗುರು, ಬುಧ; ೭ನೇ ಭಾವದಲ್ಲಿ ಚಂದ್ರ, ಸೂರ್ಯ, ಕುಜ", "Venus, Jupiter and Mercury in the 2nd with the Moon, Sun and Mars in the 7th",
      lambda: all(hs[p] == 2 for p in BEN) and all(hs[p] == 7 for p in ("Moon", "Sun", "Mars")))
    R(166, "ಚಂದ್ರನಿಂದ ೩, ೬, ೧೦, ೧೧ರಲ್ಲಿ ಉಳಿದ ಎಲ್ಲ ಗ್ರಹಗಳು", "All the other planets in the 3rd, 6th, 10th and 11th from the Moon",
      lambda: all(((hs[p] - hs["Moon"]) % 12 + 1) in (3, 6, 10, 11) for p in SEVEN if p != "Moon"))
    R(172, "ಸೂರ್ಯನಿಂದ ೩, ೫, ೧೧ರಲ್ಲಿ ಎಲ್ಲ ಗ್ರಹಗಳು", "All planets in the 3rd, 5th and 11th from the Sun",
      lambda: all(((hs[p] - hs["Sun"]) % 12 + 1) in (3, 5, 11) for p in SEVEN if p != "Sun"), R_MIN)
    R(177, "ಚಂದ್ರ ಮತ್ತು ಗುರು ಲಗ್ನದಿಂದ ಕೇಂದ್ರದಲ್ಲಿ ಶುಕ್ರನ ದೃಷ್ಟಿಯೊಂದಿಗೆ; ನೀಚ ಗ್ರಹವಿಲ್ಲ", "Moon and Jupiter in kendras aspected by Venus, with no debilitated planet",
      lambda: hs["Moon"] in KEND and hs["Jupiter"] in KEND and asp("Venus", "Moon") and asp("Venus", "Jupiter") and nodeb())
    R(179, "ಸೂರ್ಯ ಮತ್ತು ಚಂದ್ರ ಸ್ವರಾಶಿಯಲ್ಲಿ, ಒಬ್ಬರಿಗೆ ಗುರುವಿನ ದೃಷ್ಟಿ", "The Sun and Moon in their own signs, one of them aspected by Jupiter",
      lambda: own("Sun") and own("Moon") and (asp("Jupiter", "Sun") or asp("Jupiter", "Moon")))
    R(184, "ಪೂರ್ಣ ಚಂದ್ರ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ, ತಾತ್ಕಾಲಿಕ ಮಿತ್ರ ಐದು ಗ್ರಹಗಳ ದೃಷ್ಟಿ; ನೀಚ ಗ್ರಹವಿಲ್ಲ", "Full Moon in exaltation or own sign aspected by five friendly planets, with no fallen planet",
      lambda: full and (exalt("Moon") or own("Moon")) and len([p for p in SEVEN if p != "Moon" and asp(p, "Moon") and fr("Moon", p)]) >= 5 and nodeb())

    # exact placements (sign-based) from the same chapter
    def pos(lag=None, **kw):
        def f():
            if lag is not None and lagna != lag:
                return False
            for p, s in kw.items():
                if sg[p] != s:
                    return False
            return True
        return f

    def desc(lag, **kw):
        kn = [f"ಲಗ್ನ {names.RASI_KN[lag]}"] if lag is not None else []
        en = [f"Lagna {names.RASI_EN[lag]}"] if lag is not None else []
        for p, s in kw.items():
            kn.append(f"{PKN[p]} {names.RASI_KN[s]}ದಲ್ಲಿ")
            en.append(f"{p} in {names.RASI_EN[s]}")
        return "; ".join(kn), "; ".join(en)
    EX = [
        (7, dict(lag=0, Moon=0, Mars=0, Jupiter=0)),
        (8, dict(lag=0, Mars=0, Jupiter=3)),
        (13, dict(lag=11, Moon=11, Mars=9, Saturn=10, Sun=4)),
        (14, dict(lag=9, Mars=9, Moon=3)),
        (16, dict(Venus=10, Mars=0, Jupiter=3)),
        (17, dict(lag=3, Jupiter=3, Sun=0, Moon=1, Mercury=1, Venus=1)),
        (18, dict(lag=5, Moon=8, Jupiter=8, Mars=9, Mercury=5)),
        (23, dict(lag=0, Sun=4, Jupiter=4, Saturn=10, Moon=1, Mars=7)),
        (24, dict(lag=0, Sun=0, Jupiter=8, Moon=6, Saturn=6)),
        (136, dict(lag=9, Saturn=9, Sun=3, Venus=4, Mars=7, Moon=3)),
    ]
    for sl, spec in EX:
        lag = spec.pop("lag", None)
        kn, en = desc(lag, **spec)
        rules.append((sl, kn, en, pos(lag, **spec), R_STD))

    rules.append((98, "ಸಿಂಹ ಲಗ್ನ; ಸೂರ್ಯ ಸಿಂಹದಲ್ಲಿ, ಚಂದ್ರ ಮೇಷದಲ್ಲಿ, ಶನಿ ಕುಂಭದಲ್ಲಿ, ಕುಜ ಮಕರದಲ್ಲಿ, ಗುರು ಧನು ಅಥವಾ ಮೀನದಲ್ಲಿ",
                  "Lagna Simha; Sun in Simha, Moon in Mesha, Saturn in Kumbha, Mars in Makara, Jupiter in Dhanus or Meena",
                  lambda: lagna == 4 and sg["Sun"] == 4 and sg["Moon"] == 0 and sg["Saturn"] == 10 and sg["Mars"] == 9 and sg["Jupiter"] in (8, 11), R_STD))
    rules.append((138, "ಮಕರ ಲಗ್ನದಲ್ಲಿ ಶನಿ; ಕರ್ಕಾಟಕದಲ್ಲಿ ಚಂದ್ರ ಮತ್ತು ಗುರು; ಕನ್ಯೆಯಲ್ಲಿ ಬುಧ ಶುಕ್ರನ ದೃಷ್ಟಿಯೊಂದಿಗೆ",
                  "Saturn in a Makara Lagna; the Moon and Jupiter in Karka; Mercury in Kanya aspected by Venus",
                  lambda: lagna == 9 and sg["Saturn"] == 9 and sg["Moon"] == 3 and sg["Jupiter"] == 3 and sg["Mercury"] == 5 and asp("Venus", "Mercury"), R_STD))
    out, seen = [], set()
    for sl, kn, en, f, res in rules:
        try:
            ok = f()
        except Exception:
            ok = False
        if not ok:
            continue
        res = res or R_STD
        key = f"sv_{sl}"
        if key in seen:
            key += "b"
        seen.add(key)
        out.append({"kind": "raja", "key": key, "title": f"{SRC[i]} · {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}", "text": f"{(kn, en)[i]} — {res[i]}",
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if i == 0 else 'Ch.'} 35, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}"})
    return _dedupe(out)


def _dedupe(items):
    """The two rules for sl.2 (3+ and 5+ planets) should not both show."""
    keys = [x["key"] for x in items]
    if "sv_2b" in keys and "sv_2" in keys:
        items = [x for x in items if x["key"] != "sv_2"]
    return items
