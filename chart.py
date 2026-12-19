"""Birth chart (rasi + navamsa, whole-sign houses) and Vimshottari dasha."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import astro as A
import ssmodel as SS
import names as N

DASHA_ORDER = [("Ketu", 7), ("Venus", 20), ("Sun", 6), ("Moon", 10), ("Mars", 7),
               ("Rahu", 18), ("Jupiter", 16), ("Saturn", 19), ("Mercury", 17)]
DASHA_KN = {"Ketu": "ಕೇತು", "Venus": "ಶುಕ್ರ", "Sun": "ಸೂರ್ಯ", "Moon": "ಚಂದ್ರ", "Mars": "ಕುಜ",
            "Rahu": "ರಾಹು", "Jupiter": "ಗುರು", "Saturn": "ಶನಿ", "Mercury": "ಬುಧ"}
YEAR_DAYS = 365.25

BODIES = [("Sun", A.SUN), ("Moon", A.MOON), ("Mars", A.MARS), ("Mercury", A.MERCURY),
          ("Jupiter", A.JUPITER), ("Venus", A.VENUS), ("Saturn", A.SATURN)]


def navamsa_rasi(lon_deg: float) -> int:
    return int(lon_deg * 9 / 30) % 12


def _label(name, lang):
    return name if lang == "en" else N.PLANET_KN[N.PLANET_EN.index(name)]


def dasha_label(name, lang):
    return name if lang == "en" else DASHA_KN[name]


def vimshottari(moon_lon: float, birth: datetime, lang="en", years=120):
    seg = 360 / 27
    nak = int(moon_lon // seg)
    frac_elapsed = (moon_lon % seg) / seg
    lord_i = nak % 9
    balance = (1 - frac_elapsed) * DASHA_ORDER[lord_i][1]
    out = []
    start = birth - timedelta(days=(DASHA_ORDER[lord_i][1] - balance) * YEAR_DAYS)
    for k in range(9 + 1):
        name, yrs = DASHA_ORDER[(lord_i + k) % 9]
        end = start + timedelta(days=yrs * YEAR_DAYS)
        ads = []
        a_start = start
        for j in range(9):
            an, ay = DASHA_ORDER[((lord_i + k) % 9 + j) % 9]
            a_len = yrs * ay / 120
            a_end = a_start + timedelta(days=a_len * YEAR_DAYS)
            pds, p_start = [], a_start
            for q in range(9):
                pn, py = DASHA_ORDER[(((lord_i + k) % 9 + j) % 9 + q) % 9]
                p_end = p_start + timedelta(days=a_len * py / 120 * YEAR_DAYS)
                pds.append({"lord": dasha_label(pn, lang), "start": p_start.date().isoformat(),
                            "end": p_end.date().isoformat()})
                p_start = p_end
            ads.append({"lord": dasha_label(an, lang), "start": a_start.date().isoformat(),
                        "end": a_end.date().isoformat(), "pratyantar": pds})
            a_start = a_end
        out.append({"lord": dasha_label(name, lang), "key": name, "years": yrs,
                    "start": start.date().isoformat(), "end": end.date().isoformat(),
                    "start_dt": start.replace(tzinfo=None).isoformat(timespec="seconds"),
                    "end_dt": end.replace(tzinfo=None).isoformat(timespec="seconds"),
                    "antardasha": ads})
        start = end
        if (end - birth).days / YEAR_DAYS > years:
            break
    return {"balance_at_birth_years": round(balance, 3),
            "birth_dt": birth.replace(tzinfo=None).isoformat(timespec="seconds"), "mahadasha": out}


YOGINI = [("Mangala", "ಮಂಗಲಾ", 1, "Moon"), ("Pingala", "ಪಿಂಗಲಾ", 2, "Sun"), ("Dhanya", "ಧಾನ್ಯಾ", 3, "Jupiter"),
          ("Bhramari", "ಭ್ರಾಮರೀ", 4, "Mars"), ("Bhadrika", "ಭದ್ರಿಕಾ", 5, "Mercury"), ("Ulka", "ಉಲ್ಕಾ", 6, "Saturn"),
          ("Siddha", "ಸಿದ್ಧಾ", 7, "Venus"), ("Sankata", "ಸಂಕಟಾ", 8, "Rahu")]


def yogini(moon_lon: float, birth: datetime, lang="en", years=120):
    """Yogini dasha (36-year cycle). Starting yogini = (nakshatra number + 3) mod 8."""
    seg = 360 / 27
    nak = int(moon_lon // seg)
    frac_elapsed = (moon_lon % seg) / seg
    i0 = (nak + 1 + 3) % 8
    i0 = 8 if i0 == 0 else i0
    i0 -= 1
    balance = (1 - frac_elapsed) * YOGINI[i0][2]
    start = birth - timedelta(days=(YOGINI[i0][2] - balance) * YEAR_DAYS)
    out, k = [], 0
    while True:
        idx = (i0 + k) % 8
        name_en, name_kn, yrs, lord = YOGINI[idx]
        end = start + timedelta(days=yrs * YEAR_DAYS)
        out.append({"lord": name_en if lang == "en" else name_kn, "key": str(idx), "years": yrs,
                    "planet": lord, "start": start.date().isoformat(), "end": end.date().isoformat(),
                    "start_dt": start.replace(tzinfo=None).isoformat(timespec="seconds"),
                    "end_dt": end.replace(tzinfo=None).isoformat(timespec="seconds")})
        start = end
        k += 1
        if (end - birth).days / YEAR_DAYS > years:
            break
    return {"balance_at_birth_years": round(balance, 3),
            "birth_dt": birth.replace(tzinfo=None).isoformat(timespec="seconds"), "mahadasha": out}


def birth_chart(dt: datetime, lat: float, lon_: float, lang="en", system="ontikoppal"):
    jd = A.to_jd(dt)
    asc = A.ascendant(jd, lat, lon_)
    lagna = A.rasi_of(asc)
    planets = []
    lons = {}
    for name, body in BODIES:
        l, spd = A.lon_speed(body, jd)
        if name == "Moon" and system == "ontikoppal":
            l = SS.moon_lon(jd)   # Ontikoppal / Surya Siddhanta Moon, so nakshatra, pada and dasha agree with the book
        lons[name] = l
        planets.append((name, l, spd < 0 and name not in ("Sun", "Moon")))
    r = A.rahu_lon(jd)
    lons["Rahu"], lons["Ketu"] = r, (r + 180) % 360
    planets.append(("Rahu", r, True))
    planets.append(("Ketu", (r + 180) % 360, True))

    rows = []
    for name, l, retro in planets:
        n, pada = A.nakshatra_of(l)
        rs = A.rasi_of(l)
        rows.append({
            "planet": _label(name, lang), "key": name,
            "longitude": round(l, 4), "degree_in_sign": round(l % 30, 4),
            "rasi": N.pick(N.RASI_EN, N.RASI_KN, rs, lang), "rasi_no": rs + 1,
            "house": (rs - lagna) % 12 + 1,
            "nakshatra": N.pick(N.NAK_EN, N.NAK_KN, n, lang), "pada": pada,
            "navamsa": N.pick(N.RASI_EN, N.RASI_KN, navamsa_rasi(l), lang),
            "retrograde": retro,
        })
    nav_lagna = navamsa_rasi(asc)
    n_asc, p_asc = A.nakshatra_of(asc)
    return {
        "ayanamsa": "Lahiri", "ayanamsa_value": round(A.ayanamsa(jd), 4),
        "lagna": {"rasi": N.pick(N.RASI_EN, N.RASI_KN, lagna, lang), "rasi_no": lagna + 1,
                  "degree_in_sign": round(asc % 30, 4),
                  "nakshatra": N.pick(N.NAK_EN, N.NAK_KN, n_asc, lang), "pada": p_asc,
                  "navamsa": N.pick(N.RASI_EN, N.RASI_KN, nav_lagna, lang)},
        "planets": rows,
        "moon": {"longitude": lons["Moon"], "rasi_no": A.rasi_of(lons["Moon"]) + 1,
                 "nakshatra_no": A.nakshatra_of(lons["Moon"])[0] + 1,
                 "pada": A.nakshatra_of(lons["Moon"])[1]},
        "manglik": manglik(lagna, lons),
        "dasha": vimshottari(lons["Moon"], dt, lang),
        "_lons": lons, "_lagna": lagna,
    }


def manglik(lagna: int, lons: dict):
    """Kuja dosha: Mars in 1,2,4,7,8,12 from Lagna / Moon / Venus (strength by count)."""
    bad = {1, 2, 4, 7, 8, 12}
    mars = A.rasi_of(lons["Mars"])
    ref = {"lagna": lagna, "moon": A.rasi_of(lons["Moon"]), "venus": A.rasi_of(lons["Venus"])}
    res = {k: ((mars - v) % 12 + 1) in bad for k, v in ref.items()}
    res["mars_house_from_lagna"] = (mars - lagna) % 12 + 1
    res["present_from_lagna"] = res["lagna"]
    res["present_any"] = any(res[k] for k in ("lagna", "moon", "venus"))
    return res
