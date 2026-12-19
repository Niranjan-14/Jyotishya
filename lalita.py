"""Koota-wise guna as printed in the Vadhu-Vara Vivaha Ghatitartha Chandrika (Lalita Jyotishyalaya).
Eight kootas carry points (36 in all, 18 needed); mahendra, stri-deergha, rajju and vedha carry none and are marked '+' when satisfied."""
import gunagrid, lalita_data as D, names as N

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
        "vedha": frozenset((bn, gn)) not in VEDHA and not (bn == 0 and gn == 0),
        "varna": 1 if D.VR[gr] >= D.VR[br] else 0,
        "nadi": 8 if NADI(bn) != NADI(gn) else 0}


def book(bride_moon: float, groom_moon: float, lang="en"):
    i, j = gunagrid.slot(bride_moon), gunagrid.slot(groom_moon)
    kn = lang == "kn"
    p = parts(i, j)
    printed = D.G[i][j]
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
    if pts != printed:
        note = ("ಪುಸ್ತಕದಲ್ಲಿ ಮುದ್ರಿತ ಒಟ್ಟು ಮತ್ತು ಅದರ ಸಾಲುಗಳ ಮೊತ್ತ ಬೇರೆ ಬೇರೆ (ಪುಸ್ತಕದ ಮುದ್ರಣ ವ್ಯತ್ಯಾಸ)." if kn else
                "The book's own printed total and the sum of its rows differ for this pair (a discrepancy in the printed book).")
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
