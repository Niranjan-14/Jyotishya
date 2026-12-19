"""Strength and general nature of each dasha lord and each mahadasha-antardasha pair.

Rule based, from the classical Parashara scheme: dignity of the planet's sign, natural friendship,
house of placement, houses it rules for this lagna (yogakaraka, trikona, dusthana lord), combustion,
aspects and conjunctions of Jupiter and of the natural malefics, and the Shadbala ratio.
Rahu and Ketu take the nature of their sign lord.  This is a tendency, not a prediction of events.
"""

PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
KN = {"Sun": "ಸೂರ್ಯ", "Moon": "ಚಂದ್ರ", "Mars": "ಕುಜ", "Mercury": "ಬುಧ", "Jupiter": "ಗುರು",
      "Venus": "ಶುಕ್ರ", "Saturn": "ಶನಿ", "Rahu": "ರಾಹು", "Ketu": "ಕೇತು"}
LORD = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"]
EXALT = {"Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5, "Jupiter": 3, "Venus": 11, "Saturn": 6}
DEBIL = {k: (v + 6) % 12 for k, v in EXALT.items()}
MOOLA = {"Sun": (4, 0, 20), "Moon": (1, 4, 30), "Mars": (0, 0, 12), "Mercury": (5, 16, 20),
         "Jupiter": (8, 0, 10), "Venus": (6, 0, 15), "Saturn": (10, 0, 20)}
FRIEND = {
    "Sun": ({"Moon", "Mars", "Jupiter"}, {"Venus", "Saturn"}),
    "Moon": ({"Sun", "Mercury"}, set()),
    "Mars": ({"Sun", "Moon", "Jupiter"}, {"Mercury"}),
    "Mercury": ({"Sun", "Venus"}, {"Moon"}),
    "Jupiter": ({"Sun", "Moon", "Mars"}, {"Mercury", "Venus"}),
    "Venus": ({"Mercury", "Saturn"}, {"Sun", "Moon"}),
    "Saturn": ({"Mercury", "Venus"}, {"Sun", "Moon", "Mars"}),
}
COMBUST = {"Moon": 12, "Mars": 17, "Mercury": 14, "Jupiter": 11, "Venus": 10, "Saturn": 15}
MALEFIC = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}
ASPECTS = {"Mars": (4, 7, 8), "Jupiter": (5, 7, 9), "Saturn": (3, 7, 10)}   # houses counted from the planet
LORDSHIP = {1: 1.0, 5: 1.25, 9: 1.25, 4: 0.5, 7: 0.25, 10: 0.5, 2: 0.0, 11: -0.25, 3: -0.5, 6: -1.0, 8: -1.0, 12: -0.75}

RATING = [(3.5, "great", "ಅತಿಶುಭ", "Very favourable"), (1.5, "good", "ಶುಭ", "Favourable"),
          (-0.25, "mixed", "ಮಿಶ್ರ", "Mixed"), (-99, "hard", "ಅಶುಭ", "Challenging")]


def rating(score):
    for lim, key, kn, en in RATING:
        if score >= lim:
            return key, kn, en


def _rel(a, b):
    f, e = FRIEND[a]
    return "friend" if b in f else "enemy" if b in e else "neutral"


def _dignity(p, sign, deg):
    if EXALT.get(p) == sign:
        return "exalted", 2.0
    if DEBIL.get(p) == sign:
        return "debilitated", -2.0
    m = MOOLA.get(p)
    if m and m[0] == sign and m[1] <= deg < m[2]:
        return "moolatrikona", 1.5
    if LORD[sign] == p:
        return "own", 1.25
    r = _rel(p, LORD[sign])
    return {"friend": ("friend", 0.5), "enemy": ("enemy", -0.75), "neutral": ("neutral", 0.0)}[r]


def _text(kind, kn, **k):
    T = {
        "exalted": ("ಉಚ್ಚ ರಾಶಿಯಲ್ಲಿ ಬಲಿಷ್ಠ", "Exalted, strong"),
        "debilitated": ("ನೀಚ ರಾಶಿಯಲ್ಲಿ ಬಲಹೀನ", "Debilitated, weak"),
        "moolatrikona": ("ಮೂಲತ್ರಿಕೋಣದಲ್ಲಿ ಬಲಿಷ್ಠ", "In moolatrikona, strong"),
        "own": ("ಸ್ವಕ್ಷೇತ್ರದಲ್ಲಿ ಬಲಿಷ್ಠ", "In its own sign, strong"),
        "friend": ("ಮಿತ್ರ ರಾಶಿಯಲ್ಲಿ", "In a friend's sign"),
        "enemy": ("ಶತ್ರು ರಾಶಿಯಲ್ಲಿ", "In an enemy's sign"),
        "neutral": ("ಸಮ ರಾಶಿಯಲ್ಲಿ", "In a neutral sign"),
        "house_good": ("{h}ನೇ ಭಾವದಲ್ಲಿ (ಶುಭ ಸ್ಥಾನ)", "In house {h} (a good place)"),
        "house_bad": ("{h}ನೇ ಭಾವದಲ್ಲಿ (ದುಸ್ಥಾನ)", "In house {h} (a difficult place)"),
        "house_mid": ("{h}ನೇ ಭಾವದಲ್ಲಿ", "In house {h}"),
        "yogakaraka": ("ಕೇಂದ್ರ ಮತ್ತು ತ್ರಿಕೋಣ ಎರಡಕ್ಕೂ ಅಧಿಪತಿ (ಯೋಗಕಾರಕ)", "Rules both a kendra and a trikona (yogakaraka)"),
        "lord_good": ("{hs} ಭಾವಾಧಿಪತಿ (ಶುಭ)", "Lord of house {hs} (favourable)"),
        "lord_bad": ("{hs} ಭಾವಾಧಿಪತಿ (ಕಷ್ಟದ ಭಾವ)", "Lord of house {hs} (a difficult house)"),
        "lord_mid": ("{hs} ಭಾವಾಧಿಪತಿ", "Lord of house {hs}"),
        "combust": ("ಸೂರ್ಯನ ಸಮೀಪ ಅಸ್ತ, ಬಲ ಕಡಿಮೆ", "Combust (too close to the Sun), weakened"),
        "jup": ("ಗುರುವಿನ ಯುತಿ ಅಥವಾ ದೃಷ್ಟಿ", "Joined or aspected by Jupiter"),
        "mal": ("ಪಾಪಗ್ರಹರ ಯುತಿ ಅಥವಾ ದೃಷ್ಟಿ", "Joined or aspected by malefics"),
        "bala_hi": ("ಷಡ್ಬಲದಲ್ಲಿ ಹೆಚ್ಚು ಬಲ", "High Shadbala strength"),
        "bala_lo": ("ಷಡ್ಬಲದಲ್ಲಿ ಕಡಿಮೆ ಬಲ", "Low Shadbala strength"),
        "node": ("{p} ತಾನಿರುವ ರಾಶಿಯ ಅಧಿಪತಿ {d}ನಂತೆ ಫಲ ನೀಡುತ್ತಾನೆ", "{p} gives results like its sign lord {d}"),
    }
    a, b = T[kind]
    s = a if kn else b
    return s.format(**k)


def planet_strength(p, lons, lagna, bala_ratio, kn):
    sign = int(lons[p] // 30) % 12
    deg = lons[p] % 30
    house = (sign - lagna) % 12 + 1
    reasons = []     # (sign, text)
    score = 0.0

    def add(v, kind, **k):
        nonlocal score
        score += v
        reasons.append(("+" if v > 0 else "-" if v < 0 else "=", _text(kind, kn, **k)))

    if p in ("Rahu", "Ketu"):
        disp = LORD[sign]
        d = planet_strength(disp, lons, lagna, bala_ratio, kn)
        add(round(d["score"] * 0.5, 2), "node", p=KN[p] if kn else p, d=KN[disp] if kn else disp)
    else:
        dig, v = _dignity(p, sign, deg)
        add(v, dig)
        if p in COMBUST and p != "Moon":
            sun = lons["Sun"]
            diff = abs((lons[p] - sun + 180) % 360 - 180)
            if diff < COMBUST[p]:
                add(-0.75, "combust")
        r = bala_ratio.get(p)
        if r is not None:
            if r >= 1.2:
                add(1.0, "bala_hi")
            elif r < 0.8:
                add(-0.75, "bala_lo")
    # house placement
    mal = p in MALEFIC
    if house in (1, 4, 5, 7, 9, 10):
        add(0.75, "house_good", h=house)
    elif house in (6, 8, 12):
        if mal and house == 6:
            add(0.25, "house_mid", h=house)
        else:
            add(-0.75, "house_bad", h=house)
    elif house == 11:
        add(0.75 if mal else 0.5, "house_good", h=house)
    elif house == 3 and mal:
        add(0.5, "house_good", h=house)
    # lordship
    if p not in ("Rahu", "Ketu"):
        owned = sorted({(s - lagna) % 12 + 1 for s in range(12) if LORD[s] == p})
        lv = sum(LORDSHIP[h] for h in owned) / (1 if len(owned) == 1 else 1.6)
        hs = ", ".join(str(h) for h in owned)
        if any(h in (4, 7, 10) for h in owned) and any(h in (5, 9) for h in owned):
            add(1.5, "yogakaraka")
        elif lv >= 0.75:
            add(round(lv, 2), "lord_good", hs=hs)
        elif lv <= -0.5:
            add(round(lv, 2), "lord_bad", hs=hs)
        else:
            add(round(lv, 2), "lord_mid", hs=hs)
    # aspects and conjunctions
    jup = mals = 0
    for q in PLANETS:
        if q == p:
            continue
        qh = (int(lons[q] // 30) - lagna) % 12 + 1
        gap = (house - qh) % 12 + 1
        hit = gap == 1 or gap == 7 or (q in ASPECTS and gap in ASPECTS[q]) or (q in ("Rahu", "Ketu") and gap in (5, 9))
        if not hit:
            continue
        if q == "Jupiter":
            jup += 1
        elif q in MALEFIC:
            mals += 1
    if jup:
        add(0.5, "jup")
    if mals:
        add(-0.25 * min(mals, 2), "mal")
    key, lk, le = rating(score)
    return {"score": round(score, 2), "rating": key, "label": lk if kn else le,
            "house": house, "reasons": [{"s": s, "t": t} for s, t in reasons]}


def compute(lons, lagna, shadbala_rows, lang="en"):
    kn = lang == "kn"
    bratio = {r["planet"]: r["ratio"] for r in shadbala_rows}
    lords = {p: planet_strength(p, lons, lagna, bratio, kn) for p in PLANETS}
    pairs = {}
    for md in PLANETS:
        pairs[md] = {}
        for ad in PLANETS:
            sc = 0.55 * lords[md]["score"] + 0.45 * lords[ad]["score"]
            note = []
            if md != ad:
                mh = int(lons[md] // 30)
                ah = int(lons[ad] // 30)
                gap = (ah - mh) % 12 + 1            # house of the AD lord counted from the MD lord
                if gap in (6, 8, 12):
                    sc -= 1.0
                    note.append("ಭುಕ್ತಿನಾಥ ದಶಾನಾಥನಿಂದ %dನೇ ಭಾವದಲ್ಲಿ (ಕಷ್ಟ, ಬೃಹತ್ ಪಾರಾಶರ ಹೋರಾ ನಿಯಮ)" % gap if kn else "AD lord is in house %d from the MD lord (difficult; BPHS rule)" % gap)
                elif gap in (1, 4, 5, 7, 9, 10, 11):
                    sc += 0.75
                    note.append("ಭುಕ್ತಿನಾಥ ದಶಾನಾಥನಿಂದ %dನೇ ಭಾವದಲ್ಲಿ (ಶುಭ, ಬೃಹತ್ ಪಾರಾಶರ ಹೋರಾ ನಿಯಮ)" % gap if kn else "AD lord is in house %d from the MD lord (good; BPHS rule)" % gap)
                if md in FRIEND and ad in FRIEND:
                    r = _rel(md, ad)
                    if r == "friend":
                        sc += 0.4
                        note.append("ಇಬ್ಬರೂ ಮಿತ್ರರು" if kn else "The two lords are natural friends")
                    elif r == "enemy":
                        sc -= 0.4
                        note.append("ಇಬ್ಬರೂ ಶತ್ರುಗಳು" if kn else "The two lords are natural enemies")
            k, lk, le = rating(sc)
            pairs[md][ad] = {"score": round(sc, 2), "rating": k, "label": lk if kn else le, "note": "; ".join(note)}
    return {"lords": lords, "pairs": pairs, "names": KN if kn else {p: p for p in PLANETS}}
