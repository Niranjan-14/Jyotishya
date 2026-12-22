"""Gulika (Mandi) at birth: its house and the results of Phaladeepika (Mantreswara; Sastri's translation),
Adhyaya XXV, slokas 8-18 and 30, book pp.279-285 (second scan, 2015_92117).
Position: the day (or night) is split in eight parts and Gulika is the ascendant at the Saturn part (same parts as the
Gulika kala printed in the Ontikoppal panchanga; the app's daily panchang uses the same sunrise).  The book places it at the
END of that part; the beginning is used by some traditions, so the house at the beginning is returned as `alt_house`
when it differs.
Left out on purpose: theft, deformity, short life, leprosy, madness, poison, fire, a father's or brother's death and similar
lines.  What remains is worded as tendencies and areas needing care."""
from datetime import timedelta
import astro as A
import names as N
import grahabhava as G
import bhavesha as B
from dashaphala import LORD, KN as PKN, EXALT, FRIEND

T = G.T
T.setdefault("temper_care", ("ಕೋಪದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: temper"))
T.setdefault("fickle_care", ("ಚಂಚಲ ಮನಸ್ಸು — ಎಚ್ಚರ", "area needing care: a fickle mind"))
GUL_DAY = [7, 6, 5, 4, 3, 2, 1]  # Sunday..Saturday: part number (of 8) of Saturn by day
HOUSE = {
 1: "temper_care comfort_care", 2: "speech_care money_care conduct_care", 3: "temper_care fearless sibling_care",
 4: "kin_care comfort_care money_care", 5: "fickle_care conduct_care", 6: "enemies_win child_sukha sahasi",
 7: "temper_care hate_care conduct_care", 8: "eye_care", 9: "kin_care child_care", 10: "dharma_care kripana",
 11: "sukhi child_sukha buddhi authority_role handsome", 12: "money_care",
}
WITH = {"Sun": "father_care", "Moon": "mother_care", "Mars": "sibling_care", "Jupiter": "dharma_care", "Venus": "conduct_care"}
STRONG_LORD = "vahana kirti sukhi"
for _t in " ".join(list(HOUSE.values()) + list(WITH.values()) + [STRONG_LORD]).split():
    assert _t in T, _t


def _parts(dt, lat, lon):
    tz = dt.tzinfo
    jd = A.to_jd(dt)
    d = dt.date()
    sr = A.sunrise_no_refraction(d, lat, lon, tz)
    if jd < sr:
        d = d - timedelta(days=1)
        sr = A.sunrise_no_refraction(d, lat, lon, tz)
    _, ss = A.sunrise_sunset(d, lat, lon, tz)
    sr_next = A.sunrise_no_refraction(d + timedelta(days=1), lat, lon, tz)
    wd = (d.weekday() + 1) % 7  # Sunday = 0
    if jd < ss:
        part = (ss - sr) / 8
        k = GUL_DAY[wd]
        return sr + part * (k - 1), sr + part * k
    part = (sr_next - ss) / 8
    j = (6 - (wd + 4) % 7) % 7
    return ss + part * j, ss + part * (j + 1)


def compute(dt, lat, lon, lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    a, b = _parts(dt, lat, lon)
    sg_end = int(A.ascendant(b, lat, lon) // 30) % 12
    sg_start = int(A.ascendant(a, lat, lon) // 30) % 12
    h = (sg_end - lagna) % 12 + 1
    h2 = (sg_start - lagna) % 12 + 1
    tags = HOUSE[h].split()
    sign = {p: int(l // 30) % 12 for p, l in lons.items()}
    lord = LORD[sg_end]
    lh = (sign[lord] - lagna) % 12 + 1
    ls = sign[lord]
    friendly = lord in FRIEND and LORD[ls] in FRIEND[lord][0]
    ok = lh in (1, 4, 7, 10, 5, 9) or ls == EXALT.get(lord) or LORD[ls] == lord or friendly
    strong = ok and B._strength(rows, lord) == "strong"
    if strong:
        tags += STRONG_LORD.split()
    with_pl = []
    for p, tg in WITH.items():
        if sign.get(p) == sg_end:
            with_pl.append({"planet": PKN[p] if kn else p, "care": [T[tg][i]]})
    return {"rasi": N.pick(N.RASI_EN, N.RASI_KN, sg_end, lang), "house": h, "alt_house": h2 if h2 != h else None,
            "good": list(dict.fromkeys(T[t][i] for t in tags if not t.endswith("_care"))),
            "care": list(dict.fromkeys(T[t][i] for t in tags if t.endswith("_care"))), "with": with_pl, "strong_lord": strong}
