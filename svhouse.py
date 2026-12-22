"""House rules from Sarvartha Chintamani (Venkatesha Sharma; J. N. Bhasin's translation), the chapters on the 2nd to 5th houses.
Only rules that can be read from the chart alone are used: lords placed in angles or trines, benefics and malefics in the house,
aspects, and strength.  Rules that need a divisional chart (Navamsha, Shashti amsha), Gulika or an exact degree are left out,
and so are the lines on blindness, early loss of brothers or children, adultery and the like.  Every result is a tendency;
care points carry a safeguard."""
import yogas as Y
from dashaphala import KN as PKN, LORD, EXALT, FRIEND, DEBIL

SRC = ("ಸರ್ವಾರ್ಥ ಚಿಂತಾಮಣಿ", "Sarvartha Chintamani")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = ("Mercury", "Jupiter", "Venus")
MAL = ("Sun", "Mars", "Saturn")
KEN = (1, 4, 7, 10)
KT = (1, 4, 5, 7, 9, 10)


def compute(lons, lagna, shad_rows, lang="en"):
    kn = lang == "kn"
    pn = (lambda p: PKN[p]) if kn else (lambda p: p)
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    ch = Y.Chart(lons, lagna)
    sg = ch.sign
    out = []

    def add(kind, key, hn, text_kn, text_en):
        title = f"{hn}ನೇ ಭಾವ" if kn else f"{hn}{'st' if hn == 1 else 'nd' if hn == 2 else 'rd' if hn == 3 else 'th'} house"
        out.append({"kind": kind, "key": key, "title": title, "text": text_kn if kn else text_en,
                    "source": SRC[0 if kn else 1]})

    def lord(h): return ch.lord(h)
    def hs(p): return ch.house[p]
    def strong(p): return ratio.get(p, 0) >= 1
    def exalted(p): return sg[p] == EXALT.get(p, -1)
    def afflicted(p): return any(m != p and (sg[m] == sg[p] or ch.aspects_house(m, hs(p))) for m in MAL)
    mal_in = lambda h: [p for p in ch.occ(h) if p in MAL]
    ben_in = lambda h: [p for p in ch.occ(h) if p in BEN]

    # 2nd house
    l2 = lord(2)
    if l2 in BEN and (hs(l2) in KEN or exalted(l2)):
        add("raja", "svh2a", 2, f"೨ನೇ ಅಧಿಪತಿ {pn(l2)} ಶುಭಗ್ರಹ, ಕೇಂದ್ರ ಅಥವಾ ಉಚ್ಚದಲ್ಲಿ: ಕುಟುಂಬ ಮತ್ತು ಇತರರನ್ನು ಪೋಷಿಸುವ ಸ್ವಭಾವ, ಮೃದು ಮಾತು",
            f"The 2nd lord {l2} is a benefic placed in an angle or exalted: a nature that supports family and others, and gentle speech")
    if mal_in(2) and afflicted(l2):
        add("care", "svh2b", 2, "೨ನೇ ಭಾವದಲ್ಲಿ ಪಾಪಗ್ರಹ ಮತ್ತು ೨ನೇ ಅಧಿಪತಿಗೆ ಪಾಪಗ್ರಹ ಸಂಬಂಧ: ಜೀವನೋಪಾಯ ಶ್ರಮದಿಂದ ಬರುವ ಪ್ರವೃತ್ತಿ. ಎಚ್ಚರ: ಉಳಿತಾಯ ಮತ್ತು ಕುಟುಂಬದ ಮಾತಿನ ಬಗ್ಗೆ ನಿಯಮಿತ ಶಿಸ್ತು ಇರಲಿ.",
            "A malefic in the 2nd and the 2nd lord joined or aspected by a malefic: livelihood tends to come through effort. Care: keep a regular saving habit and watch harsh words at home.")
    if len(mal_in(2)) >= 2 and ratio.get(l2, 1) < 1 and hs(lord(1)) in (6, 8, 12) and afflicted(lord(1)):
        add("care", "svh2c", 2, "೨ನೇ ಭಾವದಲ್ಲಿ ಹಲವು ಪಾಪಗ್ರಹ, ೨ನೇ ಅಧಿಪತಿ ದುರ್ಬಲ, ಲಗ್ನಾಧಿಪತಿ ೬/೮/೧೨ರಲ್ಲಿ: ಸುಖ ಕಡಿಮೆ ಎನಿಸುವ ಕಾಲ. ಎಚ್ಚರ: ಸಾಲ ಮತ್ತು ದೊಡ್ಡ ಖರ್ಚುಗಳನ್ನು ತಪ್ಪಿಸಿ, ಹಿರಿಯರ ಸಲಹೆ ಪಡೆಯಿರಿ.",
            "Several malefics in the 2nd, a weak 2nd lord and the Lagna lord in the 6th, 8th or 12th: comfort may feel thin. Care: avoid loans and big outlays and take elders' advice.")
    # 3rd house
    l3 = lord(3)
    if ben_in(3) and strong(l3) and any(ch.aspects_house(b, 3) for b in BEN):
        add("raja", "svh3a", 3, "೩ನೇ ಭಾವದಲ್ಲಿ ಶುಭಗ್ರಹ, ಶುಭದೃಷ್ಟಿ, ೩ನೇ ಅಧಿಪತಿ ಬಲಿಷ್ಠ: ಒಡಹುಟ್ಟಿದವರ ಬೆಂಬಲ ಮತ್ತು ಸ್ವಂತ ಪ್ರಯತ್ನಕ್ಕೆ ಫಲ",
            "A benefic in the 3rd with a benefic aspect and a strong 3rd lord: support from siblings and rewards for one's own effort")
    # 4th house
    l4, l10, l12 = lord(4), lord(10), lord(12)
    if all(hs(p) in KT for p in (l2, l4, l12)):
        add("raja", "svh4a", 4, "೨, ೪ ಮತ್ತು ೧೨ನೇ ಅಧಿಪತಿಗಳು ಕೇಂದ್ರ ಅಥವಾ ತ್ರಿಕೋಣದಲ್ಲಿ: ಮನೆ ಮತ್ತು ಆಸ್ತಿ ಸುರಕ್ಷಿತ, ಸ್ಥಿರ",
            "The 2nd, 4th and 12th lords all in angles or trines: home and property stay safe and steady")
    if hs(l4) == 10 and hs(l10) == 4 and strong("Mars"):
        add("raja", "svh4b", 4, "೪ನೇ ಅಧಿಪತಿ ೧೦ರಲ್ಲಿ, ೧೦ನೇ ಅಧಿಪತಿ ೪ರಲ್ಲಿ, ಕುಜ ಬಲಿಷ್ಠ: ಸ್ಥಿರ ಆಸ್ತಿ ಗಳಿಸುವ ಪ್ರವೃತ್ತಿ",
            "The 4th lord in the 10th, the 10th lord in the 4th and a strong Mars: a tendency to build landed property")
    if mal_in(4) and any(ch.aspects_house(m, 4) for m in MAL if m not in ch.occ(4)):
        add("care", "svh4c", 4, "೪ನೇ ಭಾವದಲ್ಲಿ ಪಾಪಗ್ರಹ ಮತ್ತು ಪಾಪದೃಷ್ಟಿ: ಮನೆ-ಆಸ್ತಿ ವಿಷಯದಲ್ಲಿ ಚಿಂತೆ ಬರಬಹುದು. ಎಚ್ಚರ: ಆಸ್ತಿ ದಾಖಲೆ ಸ್ಪಷ್ಟವಾಗಿರಲಿ, ಮನೆ ಸಾಲ ಮತ್ತು ದುರಸ್ತಿ ಮುಂಚಿತವಾಗಿ ಯೋಜಿಸಿ.",
            "A malefic in the 4th with a malefic aspect: worry may come over home and property. Care: keep property papers clear and plan loans and repairs ahead.")
    if ben_in(4) and hs(l4) in KT and exalted(l4) and exalted(lord(9)):
        add("raja", "svh4d", 4, "೪ನೇ ಭಾವದಲ್ಲಿ ಶುಭಗ್ರಹ, ೪ ಮತ್ತು ೯ನೇ ಅಧಿಪತಿಗಳು ಉಚ್ಚ: ಸುಖ ಮತ್ತು ವಾಹನ ಯೋಗ",
            "A benefic in the 4th with the 4th and 9th lords exalted: comfort and conveyances")
    if hs(l10) == 4 and hs(l4) == 11 and any(ch.aspects_house(b, 1) for b in BEN):
        add("raja", "svh4e", 4, "೧೦ನೇ ಅಧಿಪತಿ ೪ರಲ್ಲಿ, ೪ನೇ ಅಧಿಪತಿ ೧೧ರಲ್ಲಿ, ಲಗ್ನಕ್ಕೆ ಶುಭದೃಷ್ಟಿ: ವಾಹನ ಲಾಭ",
            "The 10th lord in the 4th, the 4th lord in the 11th and a benefic aspect on the Lagna: gain of vehicles")
    # 5th house
    l5 = lord(5)
    if hs(lord(1)) == 5 and strong(l5) and strong("Jupiter"):
        add("raja", "svh5a", 5, "ಲಗ್ನಾಧಿಪತಿ ೫ನೇ ಭಾವದಲ್ಲಿ, ೫ನೇ ಅಧಿಪತಿ ಮತ್ತು ಗುರು ಬಲಿಷ್ಠ: ಮಕ್ಕಳ ವಿಷಯದಲ್ಲಿ ಶುಭ ಪ್ರವೃತ್ತಿ",
            "The Lagna lord in the 5th with a strong 5th lord and Jupiter: a favourable tendency in matters of children")
    out += _raja(ch, sg, ratio, kn, pn)
    return out


def _raja(ch, sg, ratio, kn, pn):
    out = []
    own = lambda p: LORD[sg[p]] == p
    ex = lambda p: EXALT.get(p) == sg[p]
    strong = lambda p: ratio.get(p, 0) >= 1

    def add(kind, key, tkn, ten, xkn, xen):
        out.append({"kind": kind, "key": key, "title": tkn if kn else ten, "text": xkn if kn else xen,
                    "source": SRC[0 if kn else 1]})
    exalted = [p for p in SEVEN if ex(p)]
    if len(exalted) >= 5:
        add("raja", "svr1", "ಉಚ್ಚ ಗ್ರಹಗಳ ಯೋಗ", "Many exalted planets",
            f"ಐದು ಅಥವಾ ಹೆಚ್ಚು ಗ್ರಹಗಳು ಉಚ್ಚ ರಾಶಿಯಲ್ಲಿ ({', '.join(pn(p) for p in exalted)}): ಅಸಾಧಾರಣ ಸ್ಥಾನಮಾನ ಮತ್ತು ಅಧಿಕಾರದ ಪ್ರವೃತ್ತಿ",
            f"Five or more planets in their exaltation signs ({', '.join(exalted)}): a tendency to unusual standing and authority")
    if all(own(p) for p in SEVEN):
        add("raja", "svr3", "ಎಲ್ಲ ಗ್ರಹ ಸ್ವರಾಶಿ", "All planets in own signs",
            "ಎಲ್ಲ ಗ್ರಹಗಳು ಸ್ವರಾಶಿಯಲ್ಲಿ: ಅರಸನಿಗೆ ಸಮಾನ ಸ್ಥಾನದ ಪ್ರವೃತ್ತಿ", "All planets in their own signs: a tendency to a standing close to a ruler's")
    fr = []
    for p in exalted:
        f = [q for q in SEVEN if q != p and q in FRIEND[p][0] and (sg[q] == sg[p] or ch.aspects_house(q, ch.house[p]))]
        if f:
            fr.append((p, f[0]))
    if fr:
        add("raja", "svr5", "ಉಚ್ಚ ಗ್ರಹಕ್ಕೆ ಮಿತ್ರ ಸಂಬಂಧ", "An exalted planet with a friend",
            "; ".join(f"{pn(p)} ಉಚ್ಚ, ಮಿತ್ರ {pn(q)} ಸಂಬಂಧ" for p, q in fr) + ": ಧನ ಮತ್ತು ಸ್ನೇಹಿತರ ಸಹಕಾರದಿಂದ ಯಶಸ್ಸಿನ ಪ್ರವೃತ್ತಿ",
            "; ".join(f"{p} exalted with its friend {q}" for p, q in fr) + ": success through wealth and the cooperation of friends")
    if ch.house["Moon"] == 1 and ch.house["Jupiter"] == 4 and ch.house["Venus"] == 10 and (ex("Saturn") or own("Saturn")):
        add("raja", "svr9", "ಚಂದ್ರ-ಗುರು-ಶುಕ್ರ ಯೋಗ", "Moon, Jupiter and Venus in angles",
            "ಚಂದ್ರ ಲಗ್ನದಲ್ಲಿ, ಗುರು ೪ರಲ್ಲಿ, ಶುಕ್ರ ೧೦ರಲ್ಲಿ, ಶನಿ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ: ಉನ್ನತ ಸ್ಥಾನದ ಯೋಗ",
            "Moon in the Lagna, Jupiter in the 4th, Venus in the 10th and Saturn exalted or in own sign: a yoga of high standing")
    ben = [p for p in BEN]
    if all(ch.house[p] in KT for p in ben) and all(ch.house[p] in (3, 6, 11) for p in MAL) and strong(ch.lord(1)):
        add("raja", "svr11", "ಶುಭ ಕೇಂದ್ರ, ಪಾಪ ೩-೬-೧೧", "Benefics in angles, malefics in 3, 6, 11",
            "ಶುಭಗ್ರಹರು ಕೇಂದ್ರ-ತ್ರಿಕೋಣದಲ್ಲಿ, ಪಾಪಗ್ರಹರು ೩, ೬, ೧೧ರಲ್ಲಿ, ಲಗ್ನಾಧಿಪತಿ ಬಲಿಷ್ಠ: ಉತ್ತಮ ಸ್ಥಾನಮಾನದ ಯೋಗ",
            "Benefics in angles or trines, malefics in the 3rd, 6th and 11th and a strong Lagna lord: a yoga of good standing")
    if ch.with_or_aspected("Jupiter", "Mercury"):
        add("raja", "svr12", "ಗುರು-ಬುಧ ಸಂಬಂಧ", "Jupiter joined or aspected by Mercury",
            "ಗುರುವಿಗೆ ಬುಧನ ಯೋಗ ಅಥವಾ ದೃಷ್ಟಿ: ಅಧಿಕಾರದಲ್ಲಿರುವವರೂ ಮಾತಿಗೆ ಮನ್ನಣೆ ಕೊಡುವ ಪ್ರವೃತ್ತಿ",
            "Jupiter joined or aspected by Mercury: even those in authority tend to give weight to one's word")
    if ch.house["Saturn"] in KT and (ex("Saturn") or own("Saturn")) and ch.aspects_house(ch.lord(10), ch.house["Saturn"]) and ch.lord(10) != "Saturn":
        add("raja", "svr20", "ಬಲಿಷ್ಠ ಶನಿ, ೧೦ನೇ ಅಧಿಪತಿ ದೃಷ್ಟಿ", "Strong Saturn aspected by the 10th lord",
            "ಶನಿ ಕೇಂದ್ರ-ತ್ರಿಕೋಣದಲ್ಲಿ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ, ೧೦ನೇ ಅಧಿಪತಿಯ ದೃಷ್ಟಿ: ಸರ್ಕಾರ ಮತ್ತು ಅಧಿಕಾರಿಗಳ ಅನುಕೂಲ",
            "Saturn exalted or in own sign in an angle or trine, aspected by the 10th lord: favour from government and authorities")
    m = ch.house["Moon"]
    if m in (4, 5, 7, 9, 10) and ch.aspects_house("Jupiter", m) and ch.aspects_house("Venus", m) and strong("Moon"):
        add("raja", "svr14", "ಬಲಿಷ್ಠ ಚಂದ್ರ, ಗುರು-ಶುಕ್ರ ದೃಷ್ಟಿ", "Strong Moon aspected by Jupiter and Venus",
            "ಚಂದ್ರ ಕೇಂದ್ರ ಅಥವಾ ತ್ರಿಕೋಣದಲ್ಲಿ ಬಲಿಷ್ಠ, ಗುರು ಮತ್ತು ಶುಕ್ರನ ದೃಷ್ಟಿ: ಉನ್ನತ ಸ್ಥಾನ ಮತ್ತು ಸುಖದ ಯೋಗ",
            "A strong Moon in an angle or trine aspected by Jupiter and Venus: a yoga of standing and comfort")
    if ch.house["Moon"] == ch.house["Jupiter"] and ch.house["Moon"] in (1, 5) and ch.lagna in (1, 4, 7, 10) and own(ch.lord(1)):
        add("raja", "svr26", "ಚಂದ್ರ-ಗುರು ಯೋಗ", "Moon with Jupiter in the 1st or 5th",
            "ಚಂದ್ರ ಮತ್ತು ಗುರು ಲಗ್ನ ಅಥವಾ ೫ನೇ ಭಾವದಲ್ಲಿ, ಸ್ಥಿರ ಲಗ್ನ, ಲಗ್ನಾಧಿಪತಿ ಸ್ವರಾಶಿಯಲ್ಲಿ: ಉನ್ನತ ಸ್ಥಾನದ ಯೋಗ",
            "Moon with Jupiter in the 1st or 5th, a fixed Lagna and the Lagna lord in its own sign: a yoga of high standing")
    # care
    j = sg["Jupiter"]
    node = [n for n in ("Rahu", "Ketu") if sg[n] == j]
    if node and any(sg[m] == j or ch.aspects_house(m, ch.house["Jupiter"]) for m in ("Sun", "Mars", "Saturn")):
        add("care", "svc1", "ಗುರು ಜೊತೆ ರಾಹು/ಕೇತು, ಪಾಪ ಪ್ರಭಾವ", "Jupiter with a node under malefic influence",
            "ಗುರುವಿಗೆ ರಾಹು ಅಥವಾ ಕೇತು ಯೋಗ ಮತ್ತು ಪಾಪಗ್ರಹ ದೃಷ್ಟಿ: ವಿವೇಕ ಮತ್ತು ನೀತಿಯ ತೀರ್ಮಾನಗಳು ಗೊಂದಲಕ್ಕೆ ಒಳಗಾಗಬಹುದು. ಎಚ್ಚರ: ಸಹವಾಸ ಮತ್ತು ಅಡ್ಡದಾರಿಯ ಲಾಭ ತಪ್ಪಿಸಿ, ದೊಡ್ಡ ನಿರ್ಧಾರಕ್ಕೆ ಹಿರಿಯರ ಸಲಹೆ ಪಡೆಯಿರಿ.",
            "Jupiter joined by Rahu or Ketu and aspected by a malefic: judgement on right and wrong may get clouded. Care: choose company carefully, avoid shortcuts for gain and take elders' advice on big decisions.")
    if sg["Venus"] == DEBIL["Venus"]:
        add("care", "svc2", "ನೀಚ ಶುಕ್ರ", "Venus in its debilitation sign",
            "ಶುಕ್ರ ನೀಚ ರಾಶಿಯಲ್ಲಿ: ಇತರ ಶುಭ ಯೋಗಗಳ ಫಲ ಮಂದವಾಗಬಹುದು. ಎಚ್ಚರ: ಭೋಗ ಸಾಮಗ್ರಿ ಮತ್ತು ಸಂಬಂಧಗಳಲ್ಲಿ ಮಿತಿ ಇರಲಿ.",
            "Venus in its debilitation sign: the fruit of other good yogas may come slower. Care: keep a limit on luxuries and on relationship entanglements.")
    if ch.house[ch.lord(1)] == 12 and any(p in MAL for p in ch.occ(10)) and ch.sign["Mars"] == sg["Moon"]:
        add("care", "svc4", "೧೨ರಲ್ಲಿ ಲಗ್ನಾಧಿಪತಿ, ೧೦ರಲ್ಲಿ ಪಾಪಗ್ರಹ", "Lagna lord in the 12th, malefic in the 10th",
            "ಲಗ್ನಾಧಿಪತಿ ೧೨ರಲ್ಲಿ, ೧೦ರಲ್ಲಿ ಪಾಪಗ್ರಹ ಮತ್ತು ಕುಜ-ಚಂದ್ರ ಯೋಗ: ಅನ್ಯಾಯದ ದೂಷಣೆ ಮತ್ತು ಮನೆಯಿಂದ ದೂರ ಇರುವ ಸಂದರ್ಭ. ಎಚ್ಚರ: ಕೆಲಸದ ದಾಖಲೆ ಮತ್ತು ಸಂವಹನ ಲಿಖಿತವಾಗಿರಲಿ.",
            "The Lagna lord in the 12th, a malefic in the 10th and Mars with the Moon: a chance of undeserved blame and of time away from home. Care: keep work records and communication in writing.")
    return out
