"""Saturn and Jupiter phases counted from the natal Moon, in plain words with do / avoid.
Tendencies only: no events, no dates of events. Sign-change dates are astronomical, given to the month."""
from datetime import datetime, timedelta
import astro as A
import names as N

MON_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MON_KN = ["ಜನ", "ಫೆಬ್ರ", "ಮಾರ್ಚ್", "ಏಪ್ರಿ", "ಮೇ", "ಜೂನ್", "ಜುಲೈ", "ಆಗ", "ಸೆಪ್ಟೆಂ", "ಅಕ್ಟೋ", "ನವೆಂ", "ಡಿಸೆಂ"]

# Saturn from the Moon: key -> (title, what it is about, do, avoid), each (kn, en)
SAT = {
 12: (("ಸಾಡೇಸಾತಿ: ಆರಂಭ ಹಂತ", "Sade Sati: rising phase"),
      ("ಖರ್ಚು, ನಿದ್ರೆ, ಪ್ರಯಾಣ ಮತ್ತು ಬಿಟ್ಟುಕೊಡುವ ವಿಷಯಗಳಲ್ಲಿ ಪರೀಕ್ಷೆ ಇರುವ ಅವಧಿ. ಜೀವನವನ್ನು ಹಗುರಗೊಳಿಸುವ ಸಮಯ.",
       "A period that tests spending, sleep, travel and what you hold on to. A time to lighten life."),
      ("ಮಾಸಿಕ ಬಜೆಟ್ ಇಡಿ, ನಿದ್ರೆಗೆ ನಿಗದಿತ ಸಮಯ ಇರಿಸಿ, ಅನಗತ್ಯ ವಸ್ತು ಮತ್ತು ಹೊರೆ ಕಡಿಮೆ ಮಾಡಿ.",
       "Keep a monthly budget, fix a sleep time, and let go of unneeded things and burdens."),
      ("ದೊಡ್ಡ ಸಾಲ, ಯೋಚಿಸದ ಖರ್ಚು ಮತ್ತು ಅತಿಯಾದ ಪ್ರಯಾಣ.", "Big loans, unplanned spending and over-travelling.")),
 1:  (("ಸಾಡೇಸಾತಿ: ಮಧ್ಯ ಹಂತ", "Sade Sati: middle phase"),
      ("ದೇಹ, ಮನಸ್ಸು ಮತ್ತು ಸ್ವಭಾವಕ್ಕೆ ಹೆಚ್ಚು ಒತ್ತಡ ಬರಬಹುದಾದ ಅವಧಿ. ಶಿಸ್ತು ಮತ್ತು ತಾಳ್ಮೆ ಇದ್ದರೆ ಇದು ಗಟ್ಟಿಯಾಗಿ ಬೆಳೆಯುವ ಸಮಯ.",
       "A period when body, mind and temperament feel the most pressure. With discipline and patience it is a time of solid growth."),
      ("ದಿನಚರಿ, ವ್ಯಾಯಾಮ ಮತ್ತು ವಿಶ್ರಾಂತಿಯನ್ನು ಕ್ರಮವಾಗಿ ಇರಿಸಿ; ಒಂದು ಕೆಲಸವನ್ನು ತಾಳ್ಮೆಯಿಂದ ಮುಗಿಸಿ; ಹಿರಿಯರ ಸಲಹೆ ಕೇಳಿ.",
       "Keep routine, exercise and rest regular; finish one task patiently at a time; ask elders for advice."),
      ("ಕೋಪದ ನಿರ್ಧಾರ, ಆತುರ ಮತ್ತು ಒಂಟಿಯಾಗಿ ಎಲ್ಲವನ್ನೂ ಹೊರುವುದು.", "Decisions made in anger, haste, and carrying everything alone.")),
 2:  (("ಸಾಡೇಸಾತಿ: ಕೊನೆಯ ಹಂತ", "Sade Sati: setting phase"),
      ("ಕುಟುಂಬ, ಮಾತು ಮತ್ತು ಹಣದ ವಿಷಯಗಳಲ್ಲಿ ಪರೀಕ್ಷೆ ಇರುವ ಅವಧಿ. ಹೊರೆ ಕ್ರಮೇಣ ಇಳಿಯುವ ಸಮಯ.",
       "A period that tests family, speech and money. The load gradually eases."),
      ("ಮಾತನ್ನು ಮೃದುವಾಗಿಡಿ, ಉಳಿತಾಯ ಮುಂದುವರಿಸಿ, ಕುಟುಂಬದೊಂದಿಗೆ ಸಮಯ ಕಳೆಯಿರಿ.",
       "Keep speech gentle, keep saving, and spend time with family."),
      ("ಕಠಿಣ ಮಾತು, ಹಣದ ವಿಷಯದಲ್ಲಿ ಅಪರಿಚಿತರ ಮೇಲೆ ನಂಬಿಕೆ ಮತ್ತು ಕುಟುಂಬದ ವಾದ.", "Harsh words, trusting strangers with money, and family arguments.")),
 8:  (("ಅಷ್ಟಮ ಶನಿ", "Ashtama Shani (Saturn in the 8th from the Moon)"),
      ("ತಾಳ್ಮೆ ಮತ್ತು ಎಚ್ಚರ ಬೇಕಾದ ಅವಧಿ; ಕೆಲಸಗಳು ನಿಧಾನವಾಗಬಹುದು ಮತ್ತು ಅನಿರೀಕ್ಷಿತ ಖರ್ಚು ಬರಬಹುದು.",
       "A period that asks for patience and care; things may move slowly and unexpected expenses may come."),
      ("ತುರ್ತು ನಿಧಿ ಇರಿಸಿ, ವಿಮೆ ಮತ್ತು ಆರೋಗ್ಯ ತಪಾಸಣೆ ಕ್ರಮವಾಗಿ ಮಾಡಿಸಿ, ಯೋಜಿಸಿದ ಕೆಲಸ ಮಾತ್ರ ಮಾಡಿ.",
       "Keep an emergency fund, keep insurance and check-ups up to date, and stick to planned work."),
      ("ಅಪಾಯದ ಹೂಡಿಕೆ, ಜಾಮೀನು ಹಾಕುವುದು ಮತ್ತು ವೇಗದ ವಾಹನ ಚಾಲನೆ.", "Risky investments, standing guarantor, and fast driving.")),
 4:  (("ಅರ್ಧಾಷ್ಟಮ ಶನಿ (ಕಂಟಕ)", "Ardhashtama Shani, a Kantaka (Saturn in the 4th from the Moon)"),
      ("ಮನೆ, ಮನಃಶಾಂತಿ, ವಾಹನ ಮತ್ತು ತಾಯಿಯ ಯೋಗಕ್ಷೇಮದ ಕಡೆ ಹೆಚ್ಚು ಗಮನ ಬೇಕಾದ ಅವಧಿ.",
       "A period that needs extra attention to home, peace of mind, vehicles and your mother's wellbeing."),
      ("ಮನೆಯ ದುರಸ್ತಿ ಮತ್ತು ವಾಹನದ ಸೇವೆ ಸಮಯಕ್ಕೆ ಮಾಡಿ, ಮನೆಯವರೊಂದಿಗೆ ಶಾಂತವಾಗಿ ಮಾತನಾಡಿ, ವಿಶ್ರಾಂತಿ ಕಾಪಾಡಿ.",
       "Do home repairs and vehicle servicing on time, talk calmly with family, and protect your rest."),
      ("ಮನೆಯ ವಿಷಯದಲ್ಲಿ ಆತುರದ ನಿರ್ಧಾರ ಮತ್ತು ಮನೆಯಲ್ಲಿ ವಾದ.", "Hasty decisions about property, and arguments at home.")),
 7:  (("ಕಂಟಕ ಶನಿ (ಚಂದ್ರನಿಂದ ೭ನೇ)", "Kantaka Shani (Saturn in the 7th from the Moon)"),
      ("ಸಂಗಾತಿ, ಪಾಲುದಾರಿಕೆ, ವ್ಯವಹಾರ ಮತ್ತು ದೂರ ಪ್ರಯಾಣದಲ್ಲಿ ಹೆಚ್ಚು ತಾಳ್ಮೆ ಮತ್ತು ಸ್ಪಷ್ಟತೆ ಬೇಕಾದ ಅವಧಿ.",
       "A period that asks for extra patience and clarity with your partner, partnerships, business dealings and long travel."),
      ("ಒಪ್ಪಂದಗಳನ್ನು ಬರವಣಿಗೆಯಲ್ಲಿ ಇರಿಸಿ, ಪ್ರತಿಕ್ರಿಯಿಸುವ ಮೊದಲು ಕೇಳಿ, ಸಂಗಾತಿಯೊಂದಿಗೆ ಮಾತನಾಡಲು ಸಮಯ ಕೊಡಿ.",
       "Put agreements in writing, listen before reacting, and make time to talk with your partner."),
      ("ಆತುರದ ಪಾಲುದಾರಿಕೆ, ಓದದೆ ಸಹಿ ಹಾಕುವುದು ಮತ್ತು ಕಠಿಣ ಮಾತು.", "Hasty partnerships, signing without reading, and sharp words.")),
 10: (("ಕಂಟಕ ಶನಿ (ಚಂದ್ರನಿಂದ ೧೦ನೇ)", "Kantaka Shani (Saturn in the 10th from the Moon)"),
      ("ಕೆಲಸ, ಸ್ಥಾನ ಮತ್ತು ಜವಾಬ್ದಾರಿಯಲ್ಲಿ ಶಿಸ್ತು ಬೇಕಾದ ಅವಧಿ; ಒತ್ತಡ ಹೆಚ್ಚಬಹುದು, ತಾಳ್ಮೆಯ ಪ್ರಯತ್ನದಿಂದ ಫಲ.",
       "A period that asks for discipline in work, position and responsibility; pressure may rise and results come through patient effort."),
      ("ಕರ್ತವ್ಯವನ್ನು ಸ್ಥಿರವಾಗಿ ಮಾಡಿ ಮತ್ತು ಕೆಲಸದ ದಾಖಲೆ ಇರಿಸಿ.", "Do your duty steadily and keep a record of your work."),
      ("ಮೇಲಧಿಕಾರಿಗಳೊಂದಿಗೆ ವಾದ, ಅಡ್ಡದಾರಿ ಮತ್ತು ಕೋಪದಲ್ಲಿ ಕೆಲಸ ಬದಲಿಸುವ ನಿರ್ಧಾರ.", "Arguments with superiors, shortcuts, and quitting decisions made in anger.")),
}
SAT_OK = {3: ("ಶನಿ ಬೆಂಬಲ ನೀಡುವ ಸ್ಥಾನದಲ್ಲಿದ್ದಾನೆ: ಧೈರ್ಯ ಮತ್ತು ಪ್ರಯತ್ನಕ್ಕೆ ಫಲ ಸಿಗುವ ಅವಧಿ.", "Saturn is in a supportive place: effort and courage tend to be rewarded."),
          6: ("ಶನಿ ಬೆಂಬಲ ನೀಡುವ ಸ್ಥಾನದಲ್ಲಿದ್ದಾನೆ: ಸ್ಪರ್ಧೆ, ಸಾಲ ಮತ್ತು ಅಡೆತಡೆಗಳನ್ನು ಮೀರಲು ಸಹಾಯ.", "Saturn is in a supportive place: it helps you overcome competition, debts and obstacles."),
          11: ("ಶನಿ ಬೆಂಬಲ ನೀಡುವ ಸ್ಥಾನದಲ್ಲಿದ್ದಾನೆ: ನಿಯಮಿತ ಪ್ರಯತ್ನದಿಂದ ಲಾಭ ಮತ್ತು ಸ್ಥಿರತೆ.", "Saturn is in a supportive place: steady effort brings gains and stability.")}
SAT_OK_DO = ("ಈ ಬೆಂಬಲವನ್ನು ಬಳಸಿ: ಮುಂದೂಡಿದ ಒಂದು ದೊಡ್ಡ ಕೆಲಸವನ್ನು ಆರಂಭಿಸಿ, ದೀರ್ಘಕಾಲದ ಉಳಿತಾಯ ಮತ್ತು ಕೌಶಲ್ಯಕ್ಕೆ ಒತ್ತು ಕೊಡಿ.",
             "Use this support: start one postponed big task and invest in long-term savings and skills.")
SAT_OK_AV = ("ಸುಮ್ಮನೆ ಕುಳಿತು ಅವಕಾಶ ವ್ಯರ್ಥ ಮಾಡುವುದು.", "Sitting back and letting the opening pass.")
SAT_MIX = (("ಶನಿ ಮಿಶ್ರ ಸ್ಥಾನದಲ್ಲಿದ್ದಾನೆ: ವಿಶೇಷ ಒತ್ತಡವೂ ಇಲ್ಲ, ವಿಶೇಷ ಬೆಂಬಲವೂ ಇಲ್ಲ; ನಿಮ್ಮ ಪ್ರಯತ್ನ ಮತ್ತು ದಶೆ-ಭುಕ್ತಿ ಹೆಚ್ಚು ಪ್ರಭಾವ ಬೀರುತ್ತವೆ.",
            "Saturn is in a middling place: no special pressure and no special help; your own effort and your dasha matter more."),
           ("ಸ್ಥಿರ ದಿನಚರಿ ಮತ್ತು ಶಿಸ್ತಿನ ಕೆಲಸ ಮುಂದುವರಿಸಿ.", "Keep a steady routine and disciplined work."),
           ("ಅತಿಯಾದ ಚಿಂತೆ ಮತ್ತು ಕೆಲಸವನ್ನು ಮುಂದೂಡುವುದು.", "Over-worrying and postponing."))

# Jupiter from the Moon
JUP_GOOD = {2: ("ಹಣ, ಮಾತು ಮತ್ತು ಕುಟುಂಬಕ್ಕೆ ಬೆಂಬಲ", "support for money, speech and family"),
            5: ("ಮಕ್ಕಳು, ವಿದ್ಯೆ ಮತ್ತು ಬುದ್ಧಿಗೆ ಬೆಂಬಲ", "support for children, learning and judgement"),
            7: ("ಸಂಗಾತಿ ಮತ್ತು ಪಾಲುದಾರಿಕೆಗೆ ಬೆಂಬಲ", "support for partner and partnerships"),
            9: ("ಅದೃಷ್ಟ, ಗುರುಗಳು ಮತ್ತು ಧರ್ಮಕಾರ್ಯಕ್ಕೆ ಬೆಂಬಲ", "support for luck, teachers and dharma"),
            11: ("ಲಾಭ, ಸ್ನೇಹ ಮತ್ತು ಆಸೆಗಳ ಈಡೇರಿಕೆಗೆ ಬೆಂಬಲ", "support for gains, friends and wishes")}
JUP_GOOD_DO = ("ಈ ಬೆಂಬಲವನ್ನು ಬಳಸಿ: ಕಲಿಕೆ, ಶುಭ ಕಾರ್ಯ, ದಾನ ಮತ್ತು ಗುರು-ಹಿರಿಯರ ಸೇವೆ ಹೆಚ್ಚಿಸಿ.",
               "Use this support: increase learning, auspicious work, giving, and service to teachers and elders.")
JUP_GOOD_AV = ("ಅತಿಯಾದ ವಿಶ್ವಾಸ ಮತ್ತು ಬೆಂಬಲವನ್ನು ಲಘುವಾಗಿ ಪರಿಗಣಿಸುವುದು.", "Over-confidence and taking the support for granted.")
JUP_MIX = ("ಗುರು ಈ ಸ್ಥಾನದಲ್ಲಿ ವಿಶೇಷ ಬೆಂಬಲ ನೀಡುವುದಿಲ್ಲ; ಫಲ ನಿಮ್ಮ ಪ್ರಯತ್ನ ಮತ್ತು ಮಾರ್ಗದರ್ಶನದ ಮೇಲೆ ಅವಲಂಬಿತ.",
           "Jupiter gives no special help from this place; results depend on your effort and guidance.")
JUP_MIX_DO = ("ಕಲಿಕೆ ಮತ್ತು ಒಳ್ಳೆಯ ಸಹವಾಸ ಮುಂದುವರಿಸಿ; ದೊಡ್ಡ ನಿರ್ಧಾರಕ್ಕೆ ಮೊದಲು ಹಿರಿಯರ ಸಲಹೆ ಪಡೆಯಿರಿ.".replace("ಒಳ್ಳೆಯ", "ಉತ್ತಮ"),
              "Keep learning and keep good company; take an elder's advice before big decisions.")
JUP_MIX_AV = ("ಅತಿಯಾದ ಆಸೆ ಮತ್ತು ಯೋಚಿಸದ ವಾಗ್ದಾನ.", "Over-reaching and careless promises.")


def _sign_segments(body, jd0, jd1, step):
    """[[sign0-11, start_jd, end_jd]]; short retrograde dips into a neighbouring sign are absorbed."""
    segs, jd = [], jd0
    while jd <= jd1:
        sg = A.rasi_of(A.lon(body, jd))
        if segs and segs[-1][0] == sg:
            segs[-1][2] = jd
        else:
            segs.append([sg, jd, jd])
        jd += step
    changed = True
    while changed:
        changed = False
        for k in range(1, len(segs) - 1):
            if segs[k - 1][0] == segs[k + 1][0] and segs[k][2] - segs[k][1] < 200:
                segs[k - 1][2] = segs[k + 1][2]
                del segs[k:k + 2]
                changed = True
                break
    return segs


def _fmt(jd, tz, kn):
    d = A.from_jd(jd, tz)
    return f"{(MON_KN if kn else MON_EN)[d.month - 1]} {d.year}"


def compute(moon_rasi_no, when, tz, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    moon = moon_rasi_no - 1
    jd = A.to_jd(when)
    rn = lambda s: N.pick(N.RASI_EN, N.RASI_KN, s, lang)
    out = {}

    # ---------- Saturn ----------
    segs = _sign_segments(A.SATURN, jd - 365 * 33, jd + 365 * 33, 4)
    def seg_at(j):
        return next((s for s in segs if s[1] <= j <= s[2]), None)
    cur = seg_at(jd)
    house = (cur[0] - moon) % 12 + 1
    tl = []
    for s in segs:
        h = (s[0] - moon) % 12 + 1
        if h in (12, 1, 2, 8, 4, 7, 10):
            tl.append({"house": h, "rasi": rn(s[0]), "start": _fmt(s[1], tz, kn), "end": _fmt(s[2], tz, kn),
                       "now": s is cur, "past": s[2] < jd, "title": SAT[h][0][i]})
    if house in SAT:
        title, about, do, av = [x[i] if isinstance(x, tuple) else x for x in SAT[house]]
        kind = "care"
    elif house in SAT_OK:
        title, about, do, av = (L(kn, "ಶನಿ ಅನುಕೂಲ ಸ್ಥಾನದಲ್ಲಿ", "Saturn in a supportive place"), SAT_OK[house][i], SAT_OK_DO[i], SAT_OK_AV[i])
        kind = "good"
    else:
        title, about, do, av = (L(kn, "ಶನಿ ಮಿಶ್ರ ಸ್ಥಾನದಲ್ಲಿ", "Saturn in a middling place"), SAT_MIX[0][i], SAT_MIX[1][i], SAT_MIX[2][i])
        kind = "mixed"
    # Sade Sati span containing now, or the next one
    ss_signs = {(moon - 1) % 12, moon, (moon + 1) % 12}
    runs, run = [], []
    for s in segs:
        if s[0] in ss_signs:
            run.append(s)
        elif run:
            runs.append(run); run = []
    if run:
        runs.append(run)
    ss = None
    for r in runs:
        if len(r) >= 3 or r[0][1] > jd - 365 * 31:
            a, b = r[0][1], r[-1][2]
            if len(r) < 3:
                continue
            ss = {"start": _fmt(a, tz, kn), "end": _fmt(b, tz, kn), "now": a <= jd <= b, "past": b < jd}
            if b >= jd:
                break
    out["saturn"] = {"house": house, "rasi": rn(cur[0]), "kind": kind, "title": title, "about": about, "do": do, "avoid": av,
                     "since": _fmt(cur[1], tz, kn), "until": _fmt(cur[2], tz, kn), "until_iso": A.from_jd(cur[2], tz).date().isoformat(), "timeline": tl, "sade_sati": ss}

    # ---------- Jupiter ----------
    jsegs = _sign_segments(A.JUPITER, jd - 365 * 13, jd + 365 * 13, 3)
    jcur = next(s for s in jsegs if s[1] <= jd <= s[2])
    jh = (jcur[0] - moon) % 12 + 1
    good = jh in JUP_GOOD
    nxt = None
    for s in jsegs:
        if s[1] > jd and (s[0] - moon) % 12 + 1 in JUP_GOOD:
            nxt = {"rasi": rn(s[0]), "start": _fmt(s[1], tz, kn), "house": (s[0] - moon) % 12 + 1}
            break
    out["jupiter"] = {"house": jh, "rasi": rn(jcur[0]), "kind": "good" if good else "mixed",
                      "title": L(kn, "ಗುರು ಅನುಕೂಲ ಸ್ಥಾನದಲ್ಲಿ" if good else "ಗುರು ಮಿಶ್ರ ಸ್ಥಾನದಲ್ಲಿ", "Jupiter in a supportive place" if good else "Jupiter in a middling place"),
                      "about": (L(kn, "ಗುರು ಅನುಕೂಲ ಸ್ಥಾನದಲ್ಲಿದ್ದಾನೆ: ", "Jupiter is in a supportive place: ") + JUP_GOOD[jh][i] + "." if good else JUP_MIX[i]),
                      "do": (JUP_GOOD_DO[i] if good else JUP_MIX_DO[i]), "avoid": (JUP_GOOD_AV[i] if good else JUP_MIX_AV[i]),
                      "since": _fmt(jcur[1], tz, kn), "until": _fmt(jcur[2], tz, kn), "until_iso": A.from_jd(jcur[2], tz).date().isoformat(), "next_good": nxt}
    return out


def L(kn, a, b):
    return a if kn else b
