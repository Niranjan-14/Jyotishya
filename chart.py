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


KUJA_HOUSES = {1, 2, 4, 5, 7, 8, 12}                 # Ontikoppal panchanga, Angaraka dosha vichara (p.81)
KUJA_LAGNA_PCT = {0: 25, 7: 25, 9: 75, 10: 75, 8: 50, 11: 50, 1: 100, 6: 100, 2: 100, 5: 100, 3: 0, 4: 0}
KUJA_PARIHARA_TEXT = {
    2: "Mars in own, exalted or friendly sign with benefic (Moon, Mercury, Jupiter) association or aspect",
    3: "Gemini or Virgo lagna with Mars in the 2nd", 4: "Aries or Scorpio lagna with Mars in the 4th",
    5: "Capricorn or Cancer lagna with Mars in the 7th", 6: "Sagittarius or Pisces lagna with Mars in the 8th",
    7: "Taurus or Libra lagna with Mars in the 12th", 8: "Moon in Aquarius or Leo",
    9: "Jupiter or Venus in the lagna or 7th house", 10: "Mars in the 7th joined or aspected by Moon, Mercury or Jupiter",
    11: "Saturn in the 1st, 4th, 7th, 8th or 12th from lagna",
    13: "Mars joined with Moon or Jupiter, or aspected by Jupiter (Ghatitartha Chandrika p.86)",
    12: "Born in Ashwini, Mrigashira, Punarvasu, Pushya, Ashlesha, Uttara Phalguni, Swati, Anuradha, Purvashadha, Uttarashadha, Shravana, Uttarabhadra or Revati"}
KUJA_PARIHARA_KN = {
    2: "ಕುಜನು ಸ್ವಕ್ಷೇತ್ರ, ಉಚ್ಚ ಅಥವಾ ಮಿತ್ರಕ್ಷೇತ್ರದಲ್ಲಿದ್ದು ಶುಭಗ್ರಹ (ಚಂದ್ರ, ಬುಧ, ಗುರು) ಸಂಬಂಧ ಅಥವಾ ದೃಷ್ಟಿ",
    3: "ಮಿಥುನ ಅಥವಾ ಕನ್ಯಾ ಲಗ್ನದಲ್ಲಿ ಕುಜ ದ್ವಿತೀಯದಲ್ಲಿ", 4: "ಮೇಷ ಅಥವಾ ವೃಶ್ಚಿಕ ಲಗ್ನದಲ್ಲಿ ಕುಜ ಚತುರ್ಥದಲ್ಲಿ",
    5: "ಮಕರ ಅಥವಾ ಕರ್ಕಾಟಕ ಲಗ್ನದಲ್ಲಿ ಕುಜ ಸಪ್ತಮದಲ್ಲಿ", 6: "ಧನು ಅಥವಾ ಮೀನ ಲಗ್ನದಲ್ಲಿ ಕುಜ ಅಷ್ಟಮದಲ್ಲಿ",
    7: "ವೃಷಭ ಅಥವಾ ತುಲಾ ಲಗ್ನದಲ್ಲಿ ಕುಜ ದ್ವಾದಶದಲ್ಲಿ", 8: "ಚಂದ್ರ ಕುಂಭ ಅಥವಾ ಸಿಂಹ ರಾಶಿಯಲ್ಲಿ",
    9: "ಗುರು ಅಥವಾ ಶುಕ್ರ ಲಗ್ನ ಅಥವಾ ಸಪ್ತಮದಲ್ಲಿ", 10: "ಕುಜ ಸಪ್ತಮದಲ್ಲಿದ್ದು ಚಂದ್ರ, ಬುಧ ಅಥವಾ ಗುರುವಿನ ಯುತಿ/ದೃಷ್ಟಿ",
    11: "ಶನಿ ಲಗ್ನದಿಂದ 1, 4, 7, 8 ಅಥವಾ 12ನೇ ಭಾವದಲ್ಲಿ",
    12: "ಅಶ್ವಿನಿ, ಮೃಗಶಿರ, ಪುನರ್ವಸು, ಪುಷ್ಯ, ಆಶ್ಲೇಷ, ಉತ್ತರಾ ಫಲ್ಗುಣಿ, ಸ್ವಾತಿ, ಅನುರಾಧ, ಪೂರ್ವಾಷಾಢ, ಉತ್ತರಾಷಾಢ, ಶ್ರವಣ, ಉತ್ತರಾಭಾದ್ರ ಅಥವಾ ರೇವತಿ ನಕ್ಷತ್ರದಲ್ಲಿ ಜನನ"}
KUJA_PARIHARA_KN[13] = "ಕುಜನು ಚಂದ್ರ ಅಥವಾ ಗುರುವಿನೊಂದಿಗೆ ಸೇರಿದ್ದರೆ ಅಥವಾ ಗುರುವಿನ ದೃಷ್ಟಿ ಇದ್ದರೆ (ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆ ಪು.86)"
KUJA_FREE_NAK = {0, 4, 6, 7, 8, 11, 14, 16, 19, 20, 21, 25, 26}


def manglik(lagna: int, lons: dict):
    """Kuja dosha per the Ontikoppal panchanga: Mars in 1,2,4,5,7,8,12 from Lagna / Moon / Venus; lagna-based
    dosha counts double; lagna percentage; the book's cancellation rules (those checkable from the chart)."""
    rs = lambda p: A.rasi_of(lons[p])
    mars = rs("Mars")
    ref = {"lagna": lagna, "moon": rs("Moon"), "venus": rs("Venus")}
    res = {k: ((mars - v) % 12 + 1) in KUJA_HOUSES for k, v in ref.items()}
    res["mars_house_from_lagna"] = (mars - lagna) % 12 + 1
    res["present_from_lagna"] = res["lagna"]
    res["present_any"] = any(res[k] for k in ("lagna", "moon", "venus"))
    res["score"] = 2 * res["lagna"] + res["moon"] + res["venus"]          # lagna is twice as strong
    res["lagna_percent"] = KUJA_LAGNA_PCT[lagna]
    h = res["mars_house_from_lagna"]
    ben = [p for p in ("Moon", "Mercury", "Jupiter") if rs(p) == mars]
    asp = [p for p in ("Moon", "Mercury") if (rs(p) - mars) % 12 == 6] + \
          (["Jupiter"] if (rs("Jupiter") - mars) % 12 in (4, 6, 8) else [])
    par = []
    if mars in (0, 7, 9, 4, 8, 11, 3) and (ben or asp):
        par.append(2)
    if h == 2 and lagna in (2, 5): par.append(3)
    if h == 4 and lagna in (0, 7): par.append(4)
    if h == 7 and lagna in (9, 3): par.append(5)
    if h == 8 and lagna in (8, 11): par.append(6)
    if h == 12 and lagna in (1, 6): par.append(7)
    if rs("Moon") in (10, 4): par.append(8)
    if any((rs(p) - lagna) % 12 in (0, 6) for p in ("Jupiter", "Venus")): par.append(9)
    if h == 7 and (ben or asp): par.append(10)
    if ((rs("Saturn") - lagna) % 12 + 1) in (1, 4, 7, 8, 12): par.append(11)
    if int(lons["Moon"] // (360 / 27)) in KUJA_FREE_NAK: par.append(12)
    if rs("Moon") == mars or rs("Jupiter") == mars or (rs("Jupiter") - mars) % 12 in (4, 6, 8): par.append(13)
    res["parihara"] = [{"rule": r, "text": KUJA_PARIHARA_TEXT[r], "text_kn": KUJA_PARIHARA_KN[r]} for r in par]
    res["net_present"] = res["present_any"] and not par
    return res
