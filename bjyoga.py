"""Yogas from Brihat Jataka (Varahamihira; English translation with notes by V. Subrahmanya Sastri).
Ch. XIII (Moon yogas): sl.1 the Moon's house from the Sun, with the Moon's navamsa and the aspect of Jupiter or
Venus; sl.2 Adhi yoga.  Ch. XI (Raja yogas): sl.13 planets in exaltation or own sign and trine to one another,
sl.16 strong benefics in the Lagna and 4th, and sl.6, 9 and 14 (exact placements).
Longevity and disease lines of Adhi yoga are left out. Kingship is worded as authority, since these are tendencies."""
from dashaphala import KN as PKN, FRIEND
from bala import OWN
import chart as CH
import yogas as Y

SRC = ("ಬೃಹಜ್ಜಾತಕ", "Brihat Jataka")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
EXALT = {"Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5, "Jupiter": 3, "Venus": 11, "Saturn": 6}
NAVLORD = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
SLORD = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"]


def _lord_of_navamsa(lon):
    return SLORD[CH.navamsa_rasi(lon)]


def compute(lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    ch = Y.Chart(lons, lagna)
    sg, hs = ch.sign, ch.house
    ratio = {r["planet"]: r["ratio"] for r in rows}
    out = []

    def add(key, kind, title, text, ch_no, sl, page):
        out.append({"kind": kind, "key": key, "title": title[i], "text": text[i],
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Ch.'} {ch_no}, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {page}"})

    # ---- Ch. XIII sl.1: Moon's place from the Sun
    d = (sg["Moon"] - sg["Sun"]) % 12 + 1
    if d in (1, 4, 7, 10):
        lv = ("ಕನಿಷ್ಠ", "of the lowest order")
    elif d in (2, 5, 8, 11):
        lv = ("ಮಧ್ಯಮ", "of a middling order")
    else:
        lv = ("ಉತ್ತಮ", "of the highest order")
    nl = _lord_of_navamsa(lons["Moon"])
    fr = FRIEND["Moon"][0]
    own_nav = nl == "Moon"
    # "very friendly": a natural friend that is also a temporary friend (2,3,4,10,11,12 from the Moon)
    tmp = (sg.get(nl, 0) - sg["Moon"]) % 12 + 1 in (2, 3, 4, 10, 11, 12) if nl in sg else False
    adhimitra = nl in fr and tmp
    extra = ["", ""]
    if own_nav or adhimitra:
        if ch.aspects_house("Jupiter", hs["Moon"]):
            extra[0] += " ಚಂದ್ರ ಸ್ವ ಅಥವಾ ಅತಿಮಿತ್ರ ನವಾಂಶದಲ್ಲಿದ್ದು ಗುರುವಿನ ದೃಷ್ಟಿ ಇರುವುದರಿಂದ ಧನ ಸಂಪತ್ತು."
            extra[1] += " The Moon is in her own or a very friendly navamsa and Jupiter aspects her: wealth."
        if ch.aspects_house("Venus", hs["Moon"]):
            extra[0] += " ಚಂದ್ರ ಸ್ವ ಅಥವಾ ಅತಿಮಿತ್ರ ನವಾಂಶದಲ್ಲಿದ್ದು ಶುಕ್ರನ ದೃಷ್ಟಿ ಇರುವುದರಿಂದ ಸುಖ."
            extra[1] += " The Moon is in her own or a very friendly navamsa and Venus aspects her: happiness."
    add("bj_moonsun", "raja",
        ("ಸೂರ್ಯನಿಂದ ಚಂದ್ರನ ಸ್ಥಾನ", "Moon's place from the Sun"),
        (f"ಚಂದ್ರ ಸೂರ್ಯನಿಂದ {d}ನೇ ಸ್ಥಾನದಲ್ಲಿ: ಶೀಲ, ಧನ, ವಿದ್ಯೆ ಮತ್ತು ಬುದ್ಧಿ ಕೌಶಲ {lv[0]} ಮಟ್ಟದ್ದು." + extra[0],
         f"The Moon is in the {d}{'st' if d == 1 else 'nd' if d == 2 else 'rd' if d == 3 else 'th'} place from the Sun: character, wealth, learning and keenness of mind tend to be {lv[1]}." + extra[1]),
        "XIII", 1, 279)

    # ---- Ch. XIII sl.2: Adhi yoga
    ben = [p for p in ("Mercury", "Jupiter", "Venus") if (sg[p] - sg["Moon"]) % 12 + 1 in (6, 7, 8)]
    if ben:
        n = len(ben)
        names = ", ".join(PKN[p] if kn else p for p in ben)
        if n == 3:
            tk = ("ಉತ್ತುಂಗ ಸಮೃದ್ಧಿ ಮತ್ತು ಭೋಗ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ; ನಾಯಕ, ಮಂತ್ರಿ ಅಥವಾ ಆಡಳಿತಗಾರನ ಸ್ಥಾನದ ಪ್ರವೃತ್ತಿ.",
                  "great prosperity and enjoyment, success over rivals; a tendency toward a leader's, minister's or administrator's position.")
        elif n == 2:
            tk = ("ಸಮೃದ್ಧಿ ಮತ್ತು ಭೋಗ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ (ಮೂರು ಶುಭ ಗ್ರಹಗಳಿದ್ದರೆ ಇನ್ನೂ ಹೆಚ್ಚು).",
                  "prosperity and enjoyment, success over rivals (more marked with all three benefics).")
        else:
            tk = ("ಈ ಯೋಗದ ಸೌಮ್ಯ ಫಲ: ಸ್ವಲ್ಪ ಸಮೃದ್ಧಿ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ.",
                  "a mild form of the yoga: some prosperity and success over rivals.")
        add("bj_adhi", "raja", ("ಅಧಿ ಯೋಗ", "Adhi yoga"),
            (f"ಚಂದ್ರನಿಂದ 6, 7, 8ನೇ ಸ್ಥಾನಗಳಲ್ಲಿ ಶುಭ ಗ್ರಹ ({names}): {tk[0]}",
             f"Benefics ({names}) in the 6th, 7th or 8th from the Moon: {tk[1]}"), "XIII", 2, 281)

    # ---- Ch. XI sl.13: planets in exaltation or own sign, trine to one another
    good = [p for p in SEVEN if sg[p] == EXALT[p] or sg[p] in OWN[p]]
    best = []
    for g in range(4):
        grp = [p for p in good if sg[p] % 4 == g]
        if len(grp) > len(best):
            best = grp
    if len(best) >= 3:
        names = ", ".join(PKN[p] if kn else p for p in best)
        if len(best) >= 5:
            tk = ("ಸಾಮಾನ್ಯ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೂ ಅಧಿಕಾರ ಸ್ಥಾನದ ಪ್ರವೃತ್ತಿ.", "a tendency toward a position of authority even when born in an ordinary family.")
        else:
            tk = ("ಪ್ರಭಾವಿ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೆ ಅಧಿಕಾರ ಸ್ಥಾನ; ಇಲ್ಲದಿದ್ದರೆ ಸಂಪತ್ತು, ಅಧಿಕಾರವಲ್ಲ.", "authority if born in a family of standing; otherwise wealth, not rulership.")
        add("bj_raja13", "raja", ("ತ್ರಿಕೋಣ ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿ ಗ್ರಹಗಳ ಯೋಗ", "Exalted or own-sign planets in trine"),
            (f"{len(best)} ಗ್ರಹಗಳು ({names}) ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿದ್ದು ಪರಸ್ಪರ ತ್ರಿಕೋಣದಲ್ಲಿವೆ: {tk[0]}",
             f"{len(best)} planets ({names}) are in exaltation or their own sign and trine to one another: {tk[1]}"), "XI", 13, 226)

    # ---- Ch. XI sl.16: strong benefic in the Lagna and another in the 4th, the rest in 9, 2, 3, 6, 10, 11
    strong = lambda p: ratio.get(p, 0) >= 1
    ben4 = [p for p in ("Mercury", "Jupiter", "Venus", "Moon") if strong(p)]
    inl = [p for p in ben4 if hs[p] == 1]
    in4 = [p for p in ben4 if hs[p] == 4]
    if inl and in4:
        others = [p for p in SEVEN if p not in (inl[0], in4[0])]
        if all(hs[p] in (9, 2, 3, 6, 10, 11) for p in others):
            add("bj_raja16", "raja", ("ಲಗ್ನ ಮತ್ತು ಚತುರ್ಥದಲ್ಲಿ ಬಲವಾದ ಶುಭ ಗ್ರಹ", "Strong benefics in the 1st and 4th"),
                ("ಲಗ್ನದಲ್ಲಿ ಮತ್ತು 4ನೇ ಭಾವದಲ್ಲಿ ಬಲವಾದ ಶುಭ ಗ್ರಹಗಳು, ಉಳಿದ ಗ್ರಹಗಳು 9, 2, 3, 6, 10, 11ರಲ್ಲಿ: ಪ್ರಭಾವಿ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೆ ಅಧಿಕಾರ ಸ್ಥಾನ ಮತ್ತು ಧರ್ಮಶೀಲತೆ.",
                 "Strong benefics in the 1st and 4th with the other planets in the 9th, 2nd, 3rd, 6th, 10th and 11th: authority, with a virtuous nature, if born in a family of standing."),
                "XI", 16, 241)

    # ---- Ch. XI exact Raja yogas
    H = hs
    exact = []
    if ch.lagna == 1 and sg["Moon"] == 1 and H["Sun"] == 4 and H["Jupiter"] == 7 and H["Saturn"] == 10:
        exact.append(("6", 228))
    if ch.lagna == 9 and sg["Saturn"] == 9 and H["Moon"] == 3 and H["Mars"] == 6 and H["Mercury"] == 9 and H["Jupiter"] == 12:
        exact.append(("6", 228))
    if ch.lagna == 3 and sg["Jupiter"] == 3 and all(H[p] == 11 for p in ("Moon", "Venus", "Mercury")) and sg["Sun"] == 0:
        exact.append(("9", 232))
    if (ch.lagna == 0 and sg["Sun"] == 0 and sg["Moon"] == 0 and sg["Mars"] == 9 and sg["Saturn"] == 10 and sg["Jupiter"] == 8):
        exact.append(("14", 238))
    if exact:
        sl, pg = exact[0]
        add("bj_raja_exact", "raja", ("ಬೃಹಜ್ಜಾತಕ ರಾಜಯೋಗ", "Raja yoga named in Brihat Jataka"),
            ("ಗ್ರಂಥದಲ್ಲಿ ಹೇಳಿದ ವಿಶೇಷ ಗ್ರಹ ಸ್ಥಿತಿ ಇದೆ: ಪ್ರಭಾವಿ ಕುಟುಂಬದಲ್ಲಿ ಜನಿಸಿದರೆ ಅಧಿಕಾರ ಸ್ಥಾನ.",
             "One of the exact planetary arrangements the book names is present: authority if born in a family of standing."),
            "XI", sl, pg)
    return out
