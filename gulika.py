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

NEW = {
 "honest_care": ("ಹಣ-ವಸ್ತು ಕೈಗೆತ್ತಿಕೊಳ್ಳುವಾಗ ಪ್ರಾಮಾಣಿಕತೆ ಮತ್ತು ಲೆಕ್ಕದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: honesty and accounts when handling money or goods"),
 "appetite_care": ("ಆಹಾರ ಮಿತಿ ಮತ್ತು ಜೀರ್ಣದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: eating habits and digestion"),
 "children_care": ("ಮಕ್ಕಳ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: children"),
 "quarrel_care": ("ಜಗಳ ಮತ್ತು ವಾಗ್ವಾದದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: quarrels and arguments"),
 "abroad_care": ("ಮನೆಯಿಂದ ದೂರ ಇರುವ ಸಾಧ್ಯತೆ", "tendency to live away from home"),
 "intox_care": ("ಮದ್ಯ-ಮತ್ತಿನ ವಸ್ತುಗಳ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: intoxicants"),
 "vehicle_care": ("ವಾಹನದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: vehicles"),
 "elders_care": ("ಹಿರಿಯರು ಮತ್ತು ಮಕ್ಕಳೊಂದಿಗೆ ಅಂತರ ಬರುವ ಸಾಧ್ಯತೆ", "area needing care: distance from elders and children"),
 "duty_care": ("ಧರ್ಮಕಾರ್ಯ ಮತ್ತು ದಾನದಲ್ಲಿ ಹಿಂಜರಿಕೆ — ಎಚ್ಚರ", "area needing care: neglect of duties and giving"),
 "spend_care": ("ಹೆಚ್ಚು ಖರ್ಚಿನ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: heavy expenditure"),
 "partner_care": ("ಸಂಗಾತಿ ಮತ್ತು ಸಾರ್ವಜನಿಕ ಸಂಬಂಧದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: partnerships and public dealings"),
 "face_care": ("ಮುಖ, ಕಣ್ಣು ಮತ್ತು ಹಲ್ಲಿನ ಆರೋಗ್ಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: face, eyes and teeth"),
}
T.update(NEW)
SAFE = {
 "honest_care": ("ಹಣ ಮತ್ತು ವಸ್ತುಗಳಿಗೆ ಬರವಣಿಗೆಯ ಲೆಕ್ಕ ಇರಿಸಿ; ಇತರರ ಹಣ ಕೈಯಲ್ಲಿದ್ದರೆ ಇಬ್ಬರ ಸಹಿ ಇರಲಿ.", "Keep written records of money and goods, and use two signatures when handling other people's funds."),
 "comfort_care": ("ಸುಖಕ್ಕಾಗಿ ಸಾಲ ಮಾಡಬೇಡಿ; ಮೊದಲು ತುರ್ತು ನಿಧಿ.", "Do not borrow for comforts; build an emergency fund first."),
 "temper_care": ("ಕೋಪದ ಕ್ಷಣದಲ್ಲಿ ಸಹಿ, ಸಂದೇಶ ಅಥವಾ ದೊಡ್ಡ ನಿರ್ಧಾರ ಬೇಡ; ಒಂದು ರಾತ್ರಿ ಕಾಯಿರಿ.", "Do not sign, send messages or decide big things in anger; wait one night."),
 "appetite_care": ("ರಾತ್ರಿ ಹೊತ್ತಿಗೆ ಲಘು ಆಹಾರ; ವರ್ಷಕ್ಕೊಮ್ಮೆ ಸಾಮಾನ್ಯ ತಪಾಸಣೆ.", "Eat light at night and get a general check-up once a year."),
 "speech_care": ("ಹಣದ ಮಾತು ಮತ್ತು ಒಪ್ಪಂದ ಬರವಣಿಗೆಯಲ್ಲಿ ಇರಲಿ; ಮಾತು ಕೊಟ್ಟರೆ ಉಳಿಸಿಕೊಳ್ಳಿ.", "Put money talk and agreements in writing, and keep the words you give."),
 "money_care": ("ಗ್ಯಾರಂಟಿ, ಸಾಲ ಕೊಡುವುದು ಮತ್ತು ಅವಸರದ ಹೂಡಿಕೆ ತಪ್ಪಿಸಿ; ಆದಾಯದ ಒಂದು ಭಾಗ ಮೊದಲೇ ಉಳಿಸಿ.", "Avoid guarantees, loans to others and hurried investments; save a fixed share of income first."),
 "conduct_care": ("ಸ್ನೇಹ ಮತ್ತು ಸಹವಾಸ ಆರಿಸುವಾಗ ಎಚ್ಚರ; ದುರ್ವ್ಯಸನಕ್ಕೆ ಅವಕಾಶ ಕೊಡಬೇಡಿ.", "Choose company with care, and give bad habits no foothold."),
 "fearless": None,
 "sibling_care": ("ಒಡಹುಟ್ಟಿದವರೊಂದಿಗೆ ಹಣದ ವ್ಯವಹಾರ ಬರವಣಿಗೆಯಲ್ಲಿ ಇರಲಿ.", "Keep money dealings with siblings in writing."),
 "intox_care": ("ಮದ್ಯ ಮತ್ತು ಮತ್ತಿನ ವಸ್ತುಗಳಿಂದ ದೂರವಿರಿ; ಅದರ ನಂತರ ವಾಹನ ಚಲಾಯಿಸಬೇಡಿ.", "Stay away from intoxicants and never drive after them."),
 "kin_care": ("ಬಂಧುಗಳಿಗೆ ಸಾಲ, ಜಾಮೀನು ಕೊಡುವ ಮೊದಲು ಯೋಚಿಸಿ.", "Think twice before lending or standing guarantee for relatives."),
 "vehicle_care": ("ವಾಹನದ ವಿಮೆ ಮತ್ತು ಸರ್ವಿಸ್ ಸಮಯಕ್ಕೆ ಮಾಡಿ; ಅತಿ ವೇಗ ಬೇಡ.", "Keep insurance and servicing on time and avoid speed."),
 "fickle_care": ("ಮನಸ್ಸು ಚಂಚಲವಾದಾಗ ದೊಡ್ಡ ನಿರ್ಧಾರ ಮುಂದೂಡಿ; ದಿನಚರಿ ಸ್ಥಿರವಾಗಿರಲಿ.", "Postpone big decisions when restless, and keep a steady routine."),
 "hate_care": ("ಸಾರ್ವಜನಿಕ ವಿವಾದ ಮತ್ತು ವ್ಯವಹಾರದ ಭಿನ್ನಾಭಿಪ್ರಾಯಗಳನ್ನು ಬರವಣಿಗೆಯಲ್ಲಿ ಇರಿಸಿ.", "Keep public and business disagreements documented and calm."),
 "partner_care": ("ವ್ಯವಹಾರದ ಪಾಲುದಾರಿಕೆಗೆ ಲಿಖಿತ ಒಪ್ಪಂದ ಮಾಡಿ.", "Sign a written agreement before any business partnership."),
 "quarrel_care": ("ಜಗಳ ಬೆಳೆಯುವ ಮುನ್ನ ಮೂರನೇ ಹಿರಿಯರ ಮಧ್ಯಸ್ಥಿಕೆ ಪಡೆಯಿರಿ.", "Bring in a respected elder before a quarrel grows."),
 "eye_care": ("ವರ್ಷಕ್ಕೊಮ್ಮೆ ಕಣ್ಣಿನ ತಪಾಸಣೆ; ಪರದೆಯ ಸಮಯ ಮಿತಿಯಲ್ಲಿ.", "Get your eyes tested yearly and limit screen time."),
 "face_care": ("ಕಣ್ಣು, ಹಲ್ಲು ಮತ್ತು ಚರ್ಮದ ನಿಯಮಿತ ತಪಾಸಣೆ.", "Regular check-ups for eyes, teeth and skin."),
 "child_care": ("ಮಕ್ಕಳೊಂದಿಗೆ ದಿನಕ್ಕೆ ಸ್ವಲ್ಪ ಸಮಯ ಕಳೆಯಿರಿ.", "Spend a little time with your children every day."),
 "children_care": ("ಮಕ್ಕಳ ಆರೋಗ್ಯ ಮತ್ತು ಶಿಕ್ಷಣದ ಬಗ್ಗೆ ನಿಯಮಿತ ಗಮನ.", "Keep regular attention on children's health and studies."),
 "elders_care": ("ಹಿರಿಯರೊಂದಿಗೆ ವಾರಕ್ಕೊಮ್ಮೆಯಾದರೂ ಮಾತನಾಡಿ.", "Speak to your elders at least weekly."),
 "duty_care": ("ದಾನ ಮತ್ತು ಕುಲಾಚಾರವನ್ನು ತಿಂಗಳಿಗೊಮ್ಮೆ ನಿಗದಿತ ದಿನದಂದು ಮಾಡಿ.", "Fix a monthly day for charity and family rites."),
 "abroad_care": ("ದೂರದ ಉದ್ಯೋಗದಲ್ಲಿದ್ದರೂ ಕುಟುಂಬದೊಂದಿಗೆ ನಿಯಮಿತ ಸಂಪರ್ಕ ಇರಲಿ.", "If you live away, keep regular contact with family."),
 "spend_care": ("ಖರ್ಚಿಗೆ ಮಾಸಿಕ ಮಿತಿ ಇರಿಸಿ ಮತ್ತು ದೊಡ್ಡ ಖರೀದಿ ಮೊದಲು ಒಂದು ವಾರ ಕಾಯಿರಿ.", "Set a monthly spending cap and wait a week before big purchases."),
 "father_care": ("ತಂದೆಯ ಆರೋಗ್ಯ ತಪಾಸಣೆ ಮತ್ತು ಸೇವೆಗೆ ಗಮನ ಕೊಡಿ.", "Pay attention to your father's check-ups and care."),
 "mother_care": ("ತಾಯಿಯ ಆರೋಗ್ಯ ತಪಾಸಣೆ ಮತ್ತು ಸೇವೆಗೆ ಗಮನ ಕೊಡಿ.", "Pay attention to your mother's check-ups and care."),
 "dharma_care": ("ಟೀಕೆ ಮತ್ತು ವಾದಕ್ಕಿಂತ ಹಿರಿಯರ ಮಾರ್ಗದರ್ಶನ ಆಲಿಸಿ.", "Listen to elders' guidance rather than argue or criticise."),
}
GUL_DAY = [7, 6, 5, 4, 3, 2, 1]  # Sunday..Saturday: part number (of 8) of Saturn by day
HOUSE = {
 1: "temper_care comfort_care honest_care appetite_care eye_care children_care", 2: "speech_care quarrel_care money_care abroad_care conduct_care",
 3: "temper_care intox_care fearless sibling_care", 4: "kin_care vehicle_care money_care comfort_care",
 5: "fickle_care conduct_care", 6: "enemies_win child_sukha sahasi",
 7: "temper_care quarrel_care hate_care partner_care", 8: "face_care eye_care", 9: "elders_care children_care",
 10: "duty_care dharma_care kripana", 11: "sukhi child_sukha buddhi authority_role handsome", 12: "spend_care money_care",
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
            "care": list(dict.fromkeys(T[t][i] for t in tags if t.endswith("_care"))), "with": with_pl, "strong_lord": strong,
            "safe": [SAFE[t][i] for t in dict.fromkeys(tags + [WITH[w] for w in WITH if sign.get(w) == sg_end]) if t.endswith("_care") and SAFE.get(t)]}
