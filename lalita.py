"""Koota-wise guna as printed in the Vadhu-Vara Vivaha Ghatitartha Chandrika (Lalita Jyotishyalaya).
Eight kootas carry points (36 in all, 18 needed); mahendra, stri-deergha, rajju and vedha carry none and are marked '+' when satisfied."""
import gunagrid, lalita_data as D, names as N
from ratnakara_rows import ROWS

RJ = [0] * 27
for _r, _l in enumerate([[0, 8, 9, 17, 18, 26], [1, 7, 10, 16, 19, 25], [2, 6, 11, 15, 20, 24], [3, 5, 12, 14, 21, 23], [4, 13, 22]]):
    for _n in _l:
        RJ[_n] = _r
VEDHA = {frozenset(p) for p in [(0, 17), (1, 16), (2, 15), (3, 14), (5, 21), (6, 20), (7, 19), (8, 18), (9, 26), (10, 25), (11, 24), (12, 23), (13, 22), (4, 13), (4, 22)]}
GANA = lambda n: 0 if n in D.DEVA else 1 if n in D.MAN else 2
NADI = lambda n: 0 if n in D.ADI else 1 if n in D.MAD else 2

NAMES = {  # key: (kannada, english, max)
    "dina": ("ದಿನಕೂಟ", "Dina", 3), "gana": ("ಗಣಕೂಟ", "Gana", 6), "mahendra": ("ಮಾಹೇಂದ್ರ", "Mahendra", 0),
    "stri": ("ಸ್ತ್ರೀ ದೀರ್ಘ", "Stri-deergha", 0), "yoni": ("ಯೋನಿಕೂಟ", "Yoni", 4), "rashi": ("ರಾಶಿಕೂಟ", "Rashi", 7),
    "graha": ("ಗ್ರಹಮೈತ್ರ", "Graha maitri", 5), "vashya": ("ವಶ್ಯಕೂಟ", "Vashya", 2), "rajju": ("ರಜ್ಜುಕೂಟ", "Rajju", 0),
    "vedha": ("ವೇಧಾಕೂಟ", "Vedha", 0), "varna": ("ವರ್ಣಕೂಟ", "Varna", 1), "nadi": ("ನಾಡಿಕೂಟ", "Nadi", 8)}
ORDER = ["dina", "gana", "mahendra", "stri", "yoni", "rashi", "graha", "vashya", "rajju", "vedha", "varna", "nadi"]


def parts(i, j):
    bn, gn = D.SLOT_NAK[i], D.SLOT_NAK[j]
    br, gr = i // 3, j // 3
    c = (gn - bn) % 27 + 1
    yoni = D.YT[D.YONI[bn]][D.YONI[gn]] + D.YDEV.get((bn, gn), 0) + D.CELL_YONI.get((i, j), 0)
    return {
        "dina": 3 if c % 9 in (2, 4, 6, 8, 0) else 0,
        "gana": D.GAT[GANA(bn)][GANA(gn)],
        "mahendra": c in (4, 7, 10, 13, 16, 19, 22, 25),
        "stri": c >= 10,
        "yoni": yoni,
        "rashi": D.RAT[(gr - br) % 12],
        "graha": D.GRT[D.LORD[br]][D.LORD[gr]],
        "vashya": D.VAT[br][gr],
        "rajju": RJ[bn] != RJ[gn],
        "vedha": frozenset((bn, gn)) not in VEDHA,
        "varna": 1 if D.VR[gr] >= D.VR[br] else 0,
        "nadi": 8 if NADI(bn) != NADI(gn) else 0}


def book(bride_moon: float, groom_moon: float, lang="en"):
    i, j = gunagrid.slot(bride_moon), gunagrid.slot(groom_moon)
    kn = lang == "kn"
    p = parts(i, j)
    printed = gunagrid.GRID[i][j]   # total from the Ratnakara / Ontikoppal table (verified against the scanned book)
    r = ROWS.get(i * 36 + j)
    if r:
        for key, ch in zip(("dina", "gana", "yoni", "rashi", "graha", "vashya", "varna", "nadi"), r[1:]):
            p[key] = int(ch)
        # koota flags: read from the book where available, else the book's own exception rules
        fl = r[9:13]
        rule_mah = bool(p["mahendra"]) or (p["rashi"] > 0 and p["graha"] > 0 and bool(p["rajju"]))
        rule_stri = bool(p["stri"]) or (p["rashi"] > 0 and p["graha"] > 0 and p["gana"] > 0)
        p["mahendra"] = rule_mah if fl[0] == "-" else fl[0] == "1"
        p["stri"] = rule_stri if fl[1] == "-" else fl[1] == "1"
        p["rajju"] = bool(p["rajju"]) if fl[2] == "-" else fl[2] == "1"
        p["vedha"] = bool(p["vedha"]) if fl[3] == "-" else fl[3] == "1"
    rows, pts = [], 0
    for k in ORDER:
        nm = NAMES[k]
        if nm[2]:
            pts += p[k]
            rows.append({"key": k, "name": nm[0] if kn else nm[1], "points": p[k], "max": nm[2], "mark": None})
        else:
            rows.append({"key": k, "name": nm[0] if kn else nm[1], "points": None, "max": 0, "mark": bool(p[k])})
    total = printed
    note = None
    if not r:
        note = ("ಒಟ್ಟು ಗುಣ ರತ್ನಾಕರ ಕೋಷ್ಟಕದಿಂದ; ಈ ಜೋಡಿಯ ಕೂಟವಾರು ವಿವರವನ್ನು ಪುಸ್ತಕದಿಂದ ಓದಲಾಗಲಿಲ್ಲ, ಆದ್ದರಿಂದ ಕೆಳಗಿನ ಸಾಲುಗಳು ಒಟ್ಟಿಗೆ ಹೊಂದದಿರಬಹುದು."
                if kn else
                "The total is from the Ratnakara table; the koota-wise break-up for this pair could not be read from the book, so the rows below may not add up to it.")
    sat = sum(1 for r in rows if (r["points"] or 0) > 0 or r["mark"])
    ok = total >= 18
    if total > 24:
        band = ("ಉತ್ತಮ", "Uttama (above 24)")
    elif total >= 18:
        band = ("ಮಧ್ಯಮ", "Madhyama (18 to 24)")
    else:
        band = ("ಅಧಮ (18ಕ್ಕಿಂತ ಕಡಿಮೆ)", "Below 18")
    return {"total": total, "sum": pts, "max": 36, "ok": ok, "band": band[0] if kn else band[1], "kootas": rows,
            "satisfied": sat, "note": note,
            "bride_slot": [N.pick(N.RASI_EN, N.RASI_KN, i // 3, lang), N.pick(N.NAK_EN, N.NAK_KN, D.SLOT_NAK[i], lang)],
            "groom_slot": [N.pick(N.RASI_EN, N.RASI_KN, j // 3, lang), N.pick(N.NAK_EN, N.NAK_KN, D.SLOT_NAK[j], lang)]}


# ---- the book's own same-star / stri-purva rules (Ghatitartha Chandrika p.86) ----
EKA_TROUBLE = {4, 13, 22, 2, 6, 11, 15, 20}      # Mrigashira, Chitra, Dhanishta; Krittika, Punarvasu, Uttara Phalguni, Vishakha, Uttarashadha
EKA_NO_DOSHA = {24, 14, 12, 8, 21, 7, 17}        # Purvabhadra, Swati, Hasta, Ashlesha, Shravana, Pushya, Jyeshtha
EKA_AUSPICIOUS = {15, 5, 21, 3, 7, 25, 9}        # Vishakha, Ardra, Shravana, Rohini, Pushya, Uttarabhadra, Magha
STRI_PURVA_OK = {3, 12, 15, 16, 18, 0, 4, 23, 19, 2, 6}   # groom's star in this list: bride's earlier star is no dosha
PADA_OK = {0, 4, 9, 12, 14, 19, 23}              # same star, bride earlier pada, groom later pada, same sign


def star_rules(bride_moon: float, groom_moon: float, lang="en"):
    kn = lang == "kn"
    seg = 360 / 27
    bn, gn = int(bride_moon // seg), int(groom_moon // seg)
    bp, gp = int(bride_moon % seg // (seg / 4)), int(groom_moon % seg // (seg / 4))
    br, gr = int(bride_moon // 30), int(groom_moon // 30)
    out = []
    T = lambda en, k: k if kn else en
    if bn == gn:
        if bn in EKA_TROUBLE and bn in EKA_AUSPICIOUS:
            out.append({"ok": None, "text": T("Same star (Ghatitartha Chandrika): the book names this star both as inauspicious and as auspicious for a same-star match. Ask your purohit.", "ಒಂದೇ ನಕ್ಷತ್ರ (ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆ): ಈ ನಕ್ಷತ್ರವನ್ನು ಪುಸ್ತಕ ಅಶುಭ ಮತ್ತು ಶುಭ ಎರಡೂ ಎಂದು ಹೇಳಿದೆ. ಪುರೋಹಿತರನ್ನು ಕೇಳಿ.")})
        elif bn in EKA_TROUBLE:
            out.append({"ok": False, "text": T("Same star (Ghatitartha Chandrika): the book lists this star as inauspicious for a same-star match.", "ಒಂದೇ ನಕ್ಷತ್ರ (ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆ): ಈ ನಕ್ಷತ್ರ ಏಕನಕ್ಷತ್ರ ವಿವಾಹಕ್ಕೆ ಅಶುಭ ಎಂದು ಪುಸ್ತಕ ಹೇಳಿದೆ.")})
        elif bn in EKA_NO_DOSHA or bn in EKA_AUSPICIOUS:
            out.append({"ok": True, "text": T("Same star (Ghatitartha Chandrika): the book says there is no dosha for this star.", "ಒಂದೇ ನಕ್ಷತ್ರ (ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆ): ಈ ನಕ್ಷತ್ರಕ್ಕೆ ದೋಷವಿಲ್ಲ ಎಂದು ಪುಸ್ತಕ ಹೇಳಿದೆ.")})
        else:
            out.append({"ok": None, "text": T("Same star (Ghatitartha Chandrika): this star is not in the book's lists of exceptions. Ask your purohit.", "ಒಂದೇ ನಕ್ಷತ್ರ (ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆ): ಈ ನಕ್ಷತ್ರ ಪುಸ್ತಕದ ವಿನಾಯಿತಿ ಪಟ್ಟಿಯಲ್ಲಿ ಇಲ್ಲ. ಪುರೋಹಿತರನ್ನು ಕೇಳಿ.")})
        if br == gr:
            out.append({"ok": False, "text": T("Same star and same sign: the book says this brings disagreements between the couple.", "ಏಕನಕ್ಷತ್ರ ಮತ್ತು ಏಕರಾಶಿ: ದಂಪತಿಗಳಲ್ಲಿ ಭಿನ್ನಾಭಿಪ್ರಾಯಕ್ಕೆ ಕಾರಣ ಎಂದು ಪುಸ್ತಕ ಹೇಳಿದೆ.")})
            if bn in PADA_OK and bp < gp:
                out.append({"ok": True, "text": T("Same star and sign with the bride's pada earlier than the groom's: the book allows the marriage for this star.", "ಒಂದೇ ನಕ್ಷತ್ರ-ರಾಶಿ, ವಧುವಿನ ಪಾದ ವರನ ಪಾದಕ್ಕಿಂತ ಮೊದಲು: ಈ ನಕ್ಷತ್ರಕ್ಕೆ ವಿವಾಹ ಮಾಡಬಹುದು ಎಂದು ಪುಸ್ತಕ ಹೇಳಿದೆ.")})
    elif bn < gn:
        if gn in STRI_PURVA_OK:
            out.append({"ok": True, "text": T("Bride's star comes before the groom's (stri-purva): no dosha, as the groom's star is in the book's list.", "ವಧುವಿನ ನಕ್ಷತ್ರ ವರನದಕ್ಕಿಂತ ಮೊದಲು (ಸ್ತ್ರೀ ಪೂರ್ವ): ವರನ ನಕ್ಷತ್ರ ಪುಸ್ತಕದ ಪಟ್ಟಿಯಲ್ಲಿರುವುದರಿಂದ ದೋಷವಿಲ್ಲ.")})
        else:
            out.append({"ok": None, "text": T("Bride's star comes before the groom's (stri-purva): the groom's star is not in the book's list of exceptions. Ask your purohit.", "ವಧುವಿನ ನಕ್ಷತ್ರ ವರನದಕ್ಕಿಂತ ಮೊದಲು (ಸ್ತ್ರೀ ಪೂರ್ವ): ವರನ ನಕ್ಷತ್ರ ಪುಸ್ತಕದ ವಿನಾಯಿತಿ ಪಟ್ಟಿಯಲ್ಲಿ ಇಲ್ಲ. ಪುರೋಹಿತರನ್ನು ಕೇಳಿ.")})
    return out
