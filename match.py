"""Kundali Milan: Ashtakoota (36 guna, North/Common) and Dashakoota (10 porutham, South/Karnataka).

All inputs are moon longitudes (sidereal) of bride and groom, so it works from full birth data or
from just janma nakshatra + pada (if birth time is unknown).
"""
import astro as A
import names as N

# ---- static tables -------------------------------------------------------------------------
LORD = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars",
        "Jupiter", "Saturn", "Saturn", "Jupiter"]

FRIENDS = {
    "Sun": {"Moon", "Mars", "Jupiter"}, "Moon": {"Sun", "Mercury"},
    "Mars": {"Sun", "Moon", "Jupiter"}, "Mercury": {"Sun", "Venus"},
    "Jupiter": {"Sun", "Moon", "Mars"}, "Venus": {"Mercury", "Saturn"},
    "Saturn": {"Mercury", "Venus"},
}
ENEMIES = {
    "Sun": {"Venus", "Saturn"}, "Moon": set(), "Mars": {"Mercury"},
    "Mercury": {"Moon"}, "Jupiter": {"Mercury", "Venus"},
    "Venus": {"Sun", "Moon"}, "Saturn": {"Sun", "Moon", "Mars"},
}


def rel(a, b):
    """a's attitude toward b: 1 friend, 0 neutral, -1 enemy."""
    if a == b or b in FRIENDS[a]:
        return 1
    if b in ENEMIES[a]:
        return -1
    return 0


# varna by rasi: 4 Brahmin ... 1 Shudra
VARNA = [3, 2, 1, 4, 3, 2, 1, 4, 3, 2, 1, 4]
VARNA_NAME = {4: "Brahmin", 3: "Kshatriya", 2: "Vaishya", 1: "Shudra"}

# vashya groups: 0 Chatushpada, 1 Manava, 2 Jalachara, 3 Vanachara, 4 Keeta
VASHYA_NAME = ["Chatushpada", "Manava", "Jalachara", "Vanachara", "Keeta"]
# rows: bride group, cols: groom group
VASHYA_PTS = [
    [2, 1, 1, 0.5, 1],
    [1, 2, 0.5, 0, 1],
    [1, 0.5, 2, 1, 1],
    [0, 0, 0, 2, 0],
    [1, 1, 1, 0, 2],
]


def vashya_group(moon_lon):
    r = A.rasi_of(moon_lon)
    d = moon_lon % 30
    if r in (0, 1):
        return 0
    if r in (2, 5, 6):
        return 1
    if r in (3, 11):
        return 2
    if r == 4:
        return 3
    if r == 7:
        return 4
    if r == 8:
        return 1 if d < 15 else 0
    if r == 9:
        return 0 if d < 15 else 2
    if r == 10:
        return 1
    return 1


# yoni: animal index per nakshatra and gender
YONI_ANIMALS = ["Horse", "Elephant", "Sheep", "Serpent", "Dog", "Cat", "Rat", "Cow", "Buffalo",
                "Tiger", "Deer", "Monkey", "Mongoose", "Lion"]
NAK_YONI = [0, 1, 2, 3, 3, 4, 5, 2, 5, 6, 6, 7, 8, 9, 8, 9, 10, 10, 4, 11, 12, 11, 13, 0, 13, 7, 1]
YONI_PTS = [
    [4, 2, 2, 3, 2, 2, 2, 1, 0, 1, 3, 3, 2, 1],
    [2, 4, 3, 3, 2, 2, 2, 2, 3, 1, 2, 3, 2, 0],
    [2, 3, 4, 2, 1, 2, 1, 3, 3, 1, 2, 0, 3, 1],
    [3, 3, 2, 4, 2, 1, 1, 1, 1, 2, 2, 2, 0, 2],
    [2, 2, 1, 2, 4, 2, 1, 2, 2, 1, 0, 2, 1, 1],
    [2, 2, 2, 1, 2, 4, 0, 2, 2, 1, 3, 3, 2, 1],
    [2, 2, 1, 1, 1, 0, 4, 2, 2, 2, 2, 2, 1, 2],
    [1, 2, 3, 1, 2, 2, 2, 4, 3, 0, 3, 2, 2, 1],
    [0, 3, 3, 1, 2, 2, 2, 3, 4, 1, 2, 2, 2, 1],
    [1, 1, 1, 2, 1, 1, 2, 0, 1, 4, 1, 1, 2, 1],
    [3, 2, 2, 2, 0, 3, 2, 3, 2, 1, 4, 2, 2, 1],
    [3, 3, 0, 2, 2, 3, 2, 2, 2, 1, 2, 4, 3, 2],
    [2, 2, 3, 0, 1, 2, 1, 2, 2, 2, 2, 3, 4, 2],
    [1, 0, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 2, 4],
]
ENEMY_YONI = {(7, 9), (1, 13), (0, 8), (4, 10), (3, 12), (11, 2), (5, 6)}

# gana per nakshatra: 0 Deva, 1 Manushya, 2 Rakshasa
NAK_GANA = [0, 1, 2, 1, 0, 1, 0, 0, 2, 2, 1, 1, 0, 2, 0, 2, 0, 2, 2, 1, 1, 0, 2, 2, 1, 1, 0]
GANA_NAME = ["Deva", "Manushya", "Rakshasa"]
GANA_PTS = [[6, 6, 0], [5, 6, 0], [1, 0, 6]]  # [bride][groom]

# rajju group per nakshatra: 0 Pada, 1 Kati, 2 Nabhi, 3 Kantha, 4 Siro
RAJJU_NAME = ["Pada (foot)", "Kati (waist)", "Nabhi (navel)", "Kantha (neck)", "Siro (head)"]
_RAJJU_GROUPS = {
    0: [0, 8, 9, 17, 18, 26], 1: [1, 7, 10, 16, 19, 25], 2: [2, 6, 11, 15, 20, 24],
    3: [3, 5, 12, 14, 21, 23], 4: [4, 13, 22],
}
NAK_RAJJU = {n: g for g, ns in _RAJJU_GROUPS.items() for n in ns}

VEDHA = {(0, 17), (1, 16), (2, 15), (3, 14), (5, 21), (6, 20), (7, 19), (8, 18), (9, 26),
         (10, 25), (11, 24), (12, 23), (4, 22), (13, 22), (4, 13)}
VEDHA_SET = VEDHA | {(b, a) for a, b in VEDHA}


def _tara_count(frm, to):
    return (to - frm) % 27 + 1


def _info(moon_lon):
    n, pada = A.nakshatra_of(moon_lon)
    return {"lon": moon_lon, "nak": n, "pada": pada, "rasi": A.rasi_of(moon_lon)}


def _ent(key, en, kn, mx, got, detail):
    return {"key": key, "name_en": en, "name_kn": kn, "max": mx, "score": got, "detail": detail}


def ashtakoota(bride_moon: float, groom_moon: float):
    b, g = _info(bride_moon), _info(groom_moon)
    out = []

    # 1 Varna
    vb, vg = VARNA[b["rasi"]], VARNA[g["rasi"]]
    out.append(_ent("varna", "Varna", "ವರ್ಣ", 1, 1 if vg >= vb else 0,
                    f"Bride {VARNA_NAME[vb]}, groom {VARNA_NAME[vg]}"))

    # 2 Vashya
    gb, gg = vashya_group(bride_moon), vashya_group(groom_moon)
    out.append(_ent("vashya", "Vashya", "ವಶ್ಯ", 2, VASHYA_PTS[gb][gg],
                    f"Bride {VASHYA_NAME[gb]}, groom {VASHYA_NAME[gg]}"))

    # 3 Tara
    c1, c2 = _tara_count(b["nak"], g["nak"]), _tara_count(g["nak"], b["nak"])
    bad1, bad2 = c1 % 9 in (3, 5, 7), c2 % 9 in (3, 5, 7)
    t = 3 if not bad1 and not bad2 else (1.5 if bad1 != bad2 else 0)
    out.append(_ent("tara", "Tara", "ತಾರಾ", 3, t,
                    f"Bride→groom count {c1}, groom→bride count {c2}"))

    # 4 Yoni
    yb, yg = NAK_YONI[b["nak"]], NAK_YONI[g["nak"]]
    ypts = YONI_PTS[yb][yg]
    if (yb, yg) in ENEMY_YONI or (yg, yb) in ENEMY_YONI:
        ypts = 0
    out.append(_ent("yoni", "Yoni", "ಯೋನಿ", 4, ypts,
                    f"Bride {YONI_ANIMALS[yb]}, groom {YONI_ANIMALS[yg]}"))

    # 5 Graha Maitri
    lb, lg = LORD[b["rasi"]], LORD[g["rasi"]]
    r1, r2 = rel(lb, lg), rel(lg, lb)
    if lb == lg:
        gm = 5
    else:
        s = r1 + r2
        gm = {2: 5, 1: 4, 0: 3 if (r1 == 0 and r2 == 0) else 1, -1: 0.5, -2: 0}[s]
        if s == 0 and (r1, r2) != (0, 0):
            gm = 1  # friend + enemy
    out.append(_ent("graha_maitri", "Graha Maitri", "ಗ್ರಹಮೈತ್ರಿ", 5, gm,
                    f"Bride rasi lord {lb}, groom rasi lord {lg}"))

    # 6 Gana
    out.append(_ent("gana", "Gana", "ಗಣ", 6, GANA_PTS[NAK_GANA[b["nak"]]][NAK_GANA[g["nak"]]],
                    f"Bride {GANA_NAME[NAK_GANA[b['nak']]]}, groom {GANA_NAME[NAK_GANA[g['nak']]]}"))

    # 7 Bhakoot
    d = (g["rasi"] - b["rasi"]) % 12 + 1
    bk_bad = d in (2, 12, 5, 9, 6, 8)
    out.append(_ent("bhakoot", "Bhakoot (Rasi)", "ಭಕೂಟ", 7, 0 if bk_bad else 7,
                    f"Groom's rasi is {d}th from bride's"))

    # 8 Nadi
    nb, ng = [0, 1, 2, 2, 1, 0][b["nak"] % 6], [0, 1, 2, 2, 1, 0][g["nak"] % 6]
    out.append(_ent("nadi", "Nadi", "ನಾಡಿ", 8, 0 if nb == ng else 8,
                    f"Bride {['Adi', 'Madhya', 'Antya'][nb]}, groom {['Adi', 'Madhya', 'Antya'][ng]}"))

    total = sum(e["score"] for e in out)

    # dosha cancellations (commonly cited parihara; confirm with a priest)
    notes = []
    same_lord = lb == lg
    friendly_lords = rel(lb, lg) == 1 and rel(lg, lb) == 1
    nadi_dosha = nb == ng
    if nadi_dosha:
        if b["rasi"] == g["rasi"] and b["nak"] != g["nak"]:
            notes.append("Nadi dosha cancelled: same rasi, different nakshatra.")
        elif b["nak"] == g["nak"] and b["pada"] != g["pada"]:
            notes.append("Nadi dosha cancelled: same nakshatra, different pada.")
        elif b["nak"] != g["nak"] and LORD[b["rasi"]] == LORD[g["rasi"]] and b["rasi"] != g["rasi"]:
            notes.append("Nadi dosha cancelled: different rasi with same rasi lord.")
        else:
            notes.append("Nadi dosha present (0/8): same Nadi.")
    if bk_bad:
        if same_lord or friendly_lords:
            notes.append("Bhakoot dosha cancelled: rasi lords are same/mutual friends.")
        else:
            notes.append("Bhakoot dosha present (0/7).")
    if NAK_GANA[b["nak"]] == 2 and NAK_GANA[g["nak"]] != 2:
        notes.append("Gana: bride Rakshasa with non-Rakshasa groom is traditionally disliked.")

    if total >= 33:
        verdict = "Excellent"
    elif total >= 25:
        verdict = "Very good"
    elif total >= 18:
        verdict = "Acceptable"
    else:
        verdict = "Not recommended"
    return {"total": total, "max": 36, "verdict": verdict, "kootas": out, "notes": notes,
            "bride": _brief(b), "groom": _brief(g)}


def _brief(i):
    return {"rasi": N.RASI_EN[i["rasi"]], "rasi_kn": N.RASI_KN[i["rasi"]],
            "nakshatra": N.NAK_EN[i["nak"]], "nakshatra_kn": N.NAK_KN[i["nak"]], "pada": i["pada"]}


# ---- Dashakoota (South Indian 10 poruthams) ---------------------------------------------------
def dashakoota(bride_moon: float, groom_moon: float):
    b, g = _info(bride_moon), _info(groom_moon)
    c = _tara_count(b["nak"], g["nak"])  # bride star -> groom star
    res = []

    def add(key, en, kn, ok, detail, weight="normal"):
        res.append({"key": key, "name_en": en, "name_kn": kn, "ok": bool(ok), "detail": detail,
                    "weight": weight})

    add("dina", "Dina Porutham", "ದಿನ ಪೊರುತ್ತಂ", c % 9 in (2, 4, 6, 8, 0), f"Count {c}, remainder {c % 9}")
    gb, gg = NAK_GANA[b["nak"]], NAK_GANA[g["nak"]]
    add("gana", "Gana Porutham", "ಗಣ", (gb, gg) in {(0, 0), (1, 1), (2, 2), (0, 1), (1, 0)},
        f"{GANA_NAME[gb]} / {GANA_NAME[gg]}")
    add("mahendra", "Mahendra Porutham", "ಮಹೇಂದ್ರ", c in (4, 7, 10, 13, 16, 19, 22, 25), f"Count {c}")
    add("stree_deergha", "Stree Deergha Porutham", "ಸ್ತ್ರೀ ದೀರ್ಘ", c >= 9,
        f"Count {c} ({'good, above 18' if c > 18 else 'medium, 9 to 18' if c >= 9 else 'poor, below 9'})")
    yb, yg = NAK_YONI[b["nak"]], NAK_YONI[g["nak"]]
    enemy = (yb, yg) in ENEMY_YONI or (yg, yb) in ENEMY_YONI
    add("yoni", "Yoni Porutham", "ಯೋನಿ", not enemy,
        f"{YONI_ANIMALS[yb]} / {YONI_ANIMALS[yg]}" + (" (enemy yonis)" if enemy else ""))
    d = (g["rasi"] - b["rasi"]) % 12 + 1
    add("rasi", "Rasi Porutham", "ರಾಶಿ", d > 6, f"Groom's rasi is {d}th from bride's")
    lb, lg = LORD[b["rasi"]], LORD[g["rasi"]]
    add("rasyadhipati", "Rasyadhipati Porutham", "ರಾಶ್ಯಾಧಿಪತಿ",
        lb == lg or (rel(lb, lg) >= 0 and rel(lg, lb) >= 0), f"{lb} / {lg}")
    vb, vg = vashya_group(bride_moon), vashya_group(groom_moon)
    add("vashya", "Vashya Porutham", "ವಶ್ಯ", VASHYA_PTS[vb][vg] >= 1, f"{VASHYA_NAME[vb]} / {VASHYA_NAME[vg]}")
    rb, rg = NAK_RAJJU[b["nak"]], NAK_RAJJU[g["nak"]]
    add("rajju", "Rajju Porutham", "ರಜ್ಜು", rb != rg, f"{RAJJU_NAME[rb]} / {RAJJU_NAME[rg]}", "critical")
    ved = (b["nak"], g["nak"]) in VEDHA_SET
    add("vedha", "Vedha Porutham", "ವೇಧ", not ved, "Afflicting star pair" if ved else "No vedha", "critical")

    good = sum(1 for r in res if r["ok"])
    critical_fail = [r["name_en"] for r in res if r["weight"] == "critical" and not r["ok"]]
    if critical_fail:
        verdict = "Not recommended (Rajju/Vedha failure)"
    elif good >= 8:
        verdict = "Excellent"
    elif good >= 6:
        verdict = "Good"
    elif good >= 5:
        verdict = "Average"
    else:
        verdict = "Not recommended"
    return {"matched": good, "max": 10, "verdict": verdict, "poruthams": res,
            "critical_failures": critical_fail}


def moon_from_nakshatra(nak_no: int, pada: int) -> float:
    """Representative moon longitude (middle of the pada) from nakshatra 1..27 and pada 1..4."""
    return ((nak_no - 1) * 360 / 27 + (pada - 0.5) * (360 / 27) / 4) % 360
