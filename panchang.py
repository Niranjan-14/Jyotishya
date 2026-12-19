"""Daily panchang: tithi, nakshatra, yoga, karana, vara + day timings, in Ontikoppal-style
'element upto time' form (elements that run during the Hindu day, sunrise to next sunrise)."""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import astro as A
import ssmodel as SS
import names as N
import ref

# weekday index 0=Sunday .. 6=Saturday ; value = 1-based eighth of daytime
RAHU = [8, 2, 7, 5, 6, 4, 3]
YAMA = [5, 4, 3, 2, 1, 7, 6]
GULIKA = [7, 6, 5, 4, 3, 2, 1]


def _fmt(dt: datetime) -> str:
    return dt.strftime("%H:%M")


def _iso(dt: datetime) -> str:
    return dt.isoformat(timespec="seconds")


VARJYA_GHATI = [50, 24, 30, 40, 14, 11, 30, 20, 32, 30, 20, 18, 22, 20, 14, 14, 10, 14, 56, 24,
                20, 10, 10, 18, 16, 24, 30]

# Amrita ghati: start of the auspicious 4-ghati window, in 60ths of the nakshatra's own duration
AMRITA_GHATI = [42, 48, 54, 52, 38, 35, 54, 44, 56, 54, 44, 42, 45, 44, 38, 38, 34, 38, 44, 48,
                44, 34, 34, 42, 40, 48, 54]


def ghati_pala(dt: datetime, sunrise: datetime, next_sunrise=None) -> str:
    """Time since sunrise in ghati:pala (1 ghati = 24 min, 1 pala = 24 s), as printed in Kannada panchangas."""
    secs = max((dt - sunrise).total_seconds(), 0)
    if secs >= 86400 * 0.99 and next_sunrise is not None and dt >= next_sunrise:
        secs = (dt - next_sunrise).total_seconds()  # ends after next sunrise: count from that sunrise
    g = int(secs // 1440)
    p = int((secs % 1440) // 24)
    return f"{g}:{p:02d}"


# Choghadiya: 8 day parts and 8 night parts, sequence by weekday (Sunday=0)
CHOG_DAY = [
    "Udveg Char Labh Amrit Kaal Shubh Rog Udveg", "Amrit Kaal Shubh Rog Udveg Char Labh Amrit",
    "Rog Udveg Char Labh Amrit Kaal Shubh Rog", "Labh Amrit Kaal Shubh Rog Udveg Char Labh",
    "Shubh Rog Udveg Char Labh Amrit Kaal Shubh", "Char Labh Amrit Kaal Shubh Rog Udveg Char",
    "Kaal Shubh Rog Udveg Char Labh Amrit Kaal"]
CHOG_NIGHT = [
    "Shubh Amrit Char Rog Kaal Labh Udveg Shubh", "Char Rog Kaal Labh Udveg Shubh Amrit Char",
    "Kaal Labh Udveg Shubh Amrit Char Rog Kaal", "Udveg Shubh Amrit Char Rog Kaal Labh Udveg",
    "Amrit Char Rog Kaal Labh Udveg Shubh Amrit", "Rog Kaal Labh Udveg Shubh Amrit Char Rog",
    "Labh Udveg Shubh Amrit Char Rog Kaal Labh"]
CHOG_KIND = {"Amrit": "good", "Shubh": "good", "Labh": "good", "Char": "neutral",
             "Udveg": "bad", "Rog": "bad", "Kaal": "bad"}


def _choghadiya(start: datetime, end: datetime, seq: str):
    part = (end - start) / 8
    out = []
    for i, name in enumerate(seq.split()):
        a, b = start + part * i, start + part * (i + 1)
        out.append({"name": name, "kind": CHOG_KIND[name], "start": _fmt(a), "end": _fmt(b),
                    "start_iso": _iso(a), "end_iso": _iso(b)})
    return out


# Gowri Panchanga (Ontikoppal general-information page, printed p.95): day and night each split into 8 parts
# (the book prints fixed 1.5 h slots from 6:00; here the parts follow actual sunrise/sunset).
# Rows = the 8 parts, columns = weekday Sun..Sat. U=Udyoga A=Amrita R=Roga V=Visha L=Labha J=Jwara K=Kalaha D=Dhana S=Shubha X=Sukha
_GW_DAY = ["UARVURV", "LVUAVJA", "VUJJJAJ", "AJLULKU", "SLARALS", "DAUSVSL", "ALVDKDD", "VDLAJLL"]
_GW_NIGHT = ["SRJLXAV", "ALURRJU", "JUKVKKS", "RDLULLA", "KRRSUSK", "LALLJDR", "UVUDLAA", "RJDLUVL"]
GOWRI_NAME = {"U": "Udyoga", "A": "Amrita", "R": "Roga", "V": "Visha", "L": "Labha", "J": "Jwara",
              "K": "Kalaha", "D": "Dhana", "S": "Shubha", "X": "Sukha"}
GOWRI_KIND = {"U": "good", "A": "good", "L": "good", "D": "good", "S": "good", "X": "good",
              "R": "bad", "V": "bad", "J": "bad", "K": "bad"}


def _gowri(start: datetime, end: datetime, table, wd: int):
    part = (end - start) / 8
    out = []
    for i in range(8):
        c = table[i][wd]
        a, b = start + part * i, start + part * (i + 1)
        out.append({"name": "gw_" + GOWRI_NAME[c], "kind": GOWRI_KIND[c], "start": _fmt(a), "end": _fmt(b),
                    "start_iso": _iso(a), "end_iso": _iso(b)})
    return out


def _span(sr: datetime, part: timedelta, k: int, tz):
    a = sr + part * (k - 1)
    b = sr + part * k
    return {"start": _fmt(a), "end": _fmt(b), "start_iso": _iso(a), "end_iso": _iso(b)}


def _elements(f, seg, count, name_fn, jd_sr, jd_next, tz, lang, number_fn=None, g_sr=None, g_srn=None):
    sr_dt = A.from_jd(g_sr if g_sr else jd_sr, tz)
    srn = A.from_jd(g_srn if g_srn else jd_next, tz)
    """List elements active between jd_sr and jd_next, each with its end time."""
    out = []
    t = jd_sr
    guard = 0
    while t < jd_next and guard < 6:
        idx = int(f(t) // seg)
        end = A.segment_end(f, seg, t)
        endl = A.from_jd(end, tz)
        out.append({
            "number": (number_fn(idx) if number_fn else idx + 1),
            "name": name_fn(idx),
            "end": _fmt(endl),
            "end_iso": _iso(endl),
            "end_ghati": ghati_pala(endl, sr_dt, srn),
            "ends_next_day": endl.date() > A.from_jd(jd_sr, tz).date(),
        })
        t = end + 1e-6
        guard += 1
    return out


def compute(day: date, lat: float, lon: float, tz_name: str = "Asia/Kolkata", lang: str = "en",
            alt: float = 0.0, center_disc: bool = False, system: str = "modern") -> dict:
    ont = system == "ontikoppal"
    f_el, f_moon, f_yoga = (SS.elongation, SS.moon_lon, SS.yoga_angle) if ont else (A.elongation, A.moon_lon, A.yoga_angle)
    f_sun = SS.sun_lon if ont else (lambda j: A.lon(A.SUN, j))
    tz = ZoneInfo(tz_name)
    sr, ss = A.sunrise_sunset(day, lat, lon, tz, alt, center_disc)
    sr_next, _ = A.sunrise_sunset(day + timedelta(days=1), lat, lon, tz, alt, center_disc)
    sr_dt, ss_dt, srn_dt = A.from_jd(sr, tz), A.from_jd(ss, tz), A.from_jd(sr_next, tz)

    wd = (day.weekday() + 1) % 7  # Sunday=0
    din = ss_dt - sr_dt
    part = din / 8
    muhurta = din / 15

    # ghati-vighati base: sunrise without refraction (matches Kannada panchanga books)
    g_sr = A.sunrise_no_refraction(day, lat, lon, tz, alt)
    g_srn = A.sunrise_no_refraction(day + timedelta(days=1), lat, lon, tz, alt)

    # ---- five limbs
    tithis = _elements(f_el, 12.0, 30,
                       lambda i: N.tithi_name(i + 1, lang), sr, sr_next, tz, lang,
                       g_sr=g_sr, g_srn=g_srn)
    for t in tithis:
        t["paksha"] = N.PAKSHA[lang][0 if t["number"] <= 15 else 1]
    naks = _elements(f_moon, 360 / 27, 27,
                     lambda i: N.pick(N.NAK_EN, N.NAK_KN, i, lang), sr, sr_next, tz, lang,
                     g_sr=g_sr, g_srn=g_srn)
    yogas = _elements(f_yoga, 360 / 27, 27,
                      lambda i: N.pick(N.YOGA_EN, N.YOGA_KN, i, lang), sr, sr_next, tz, lang,
                      g_sr=g_sr, g_srn=g_srn)
    karanas = _elements(f_el, 6.0, 60,
                        lambda i: N.karana_name(i, lang), sr, sr_next, tz, lang,
                        number_fn=lambda i: i, g_sr=g_sr, g_srn=g_srn)

    # nakshatra pada at sunrise
    nak_i, pada = A.nakshatra_of(f_moon(sr))
    if naks:
        naks[0]["pada_at_sunrise"] = pada

    # ---- month / year
    nm_prev = A.new_moon_near(sr - f_el(sr) / 12.19, f_el)
    nm_next = A.new_moon_near(nm_prev + 29.53, f_el)
    r1, r2 = A.rasi_of(f_sun(nm_prev)), A.rasi_of(f_sun(nm_next))
    adhika = r1 == r2
    month_idx = (r1 + 1) % 12  # 0 = Chaitra
    # the Hindu day is Adhika if its month shares sun-rasi at both bounding new moons
    sun_rasi = A.rasi_of(f_sun(sr))
    if adhika:
        month_idx = (r1 + 1) % 12
    saka = day.year - 78
    if month_idx >= 9 and day.month <= 4:
        saka = day.year - 79
    n = (saka + 12) % 60 or 60
    samvat = (N.SAMVATSARA_EN if lang == "en" else N.SAMVATSARA_KN)[n - 1]

    # ritu / ayana (solar, sidereal)
    ritu_i = {11: 0, 0: 0, 1: 1, 2: 1, 3: 2, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 5, 10: 5}[sun_rasi]
    ayana = ("Uttarayana" if lang == "en" else "ಉತ್ತರಾಯಣ") if sun_rasi in (9, 10, 11, 0, 1, 2) \
        else ("Dakshinayana" if lang == "en" else "ದಕ್ಷಿಣಾಯನ")

    # ---- moon rasi segments (for Chandra bala), Anandadi yoga, Panchaka, Yogini direction
    moon_rasis = []
    t = sr
    for _ in range(3):
        if t >= sr_next:
            break
        ri = int(f_moon(t) // 30)
        ne = A.segment_end(f_moon, 30, t)
        endd = A.from_jd(min(ne, sr_next), tz)
        moon_rasis.append({"rasi_no": ri + 1, "name": N.pick(N.RASI_EN, N.RASI_KN, ri, lang),
                           "end": _fmt(endd), "end_iso": _iso(endd), "ends_next_day": min(ne, sr_next) >= sr_next})
        t = ne + 0.001
    for x in naks:
        x["anandadi"] = ref.anandadi(wd, x["number"] - 1, lang)
    t0 = tithis[0]
    t_no = t0["number"]
    in_shukla = t_no <= 15
    pk = ref.panchaka((t_no - 1) % 15 + 1, wd, naks[0]["number"] - 1, lang)
    mk = ref.panchaka(t_no, wd, naks[0]["number"] - 1, lang)
    yogini = ref.yogini_direction((t_no - 1) % 15 + 1, in_shukla, lang)

    moon_rasi = A.rasi_of(f_moon(sr))
    mr = A.moonrise_moonset(day, lat, lon, tz, alt)

    # ---- varjyam (nakshatra-based, 4 ghati = 96 min)
    varjyam, amrita = [], []
    seg27 = 360 / 27
    t = sr
    for _ in range(3):
        if t >= sr_next:
            break
        i = int(f_moon(t) // seg27)
        ns = A.segment_start(f_moon, seg27, t + 0.001)
        ne = A.segment_end(f_moon, seg27, t)
        nm = N.pick(N.NAK_EN, N.NAK_KN, i, lang)
        for table, out in ((VARJYA_GHATI, varjyam), (AMRITA_GHATI, amrita)):
            v0 = A.from_jd(ns + (ne - ns) * table[i] / 60, tz)
            v1 = v0 + timedelta(minutes=96)
            if v1 > sr_dt and v0 < srn_dt:
                out.append({"start": _fmt(v0), "end": _fmt(v1), "start_iso": _iso(v0), "end_iso": _iso(v1),
                            "start_ghati": ghati_pala(v0, A.from_jd(g_sr, tz), A.from_jd(g_srn, tz)),
                            "nakshatra": nm})
        t = ne + 1e-5

    # ---- day timings
    rahu = _span(sr_dt, part, RAHU[wd], tz)
    yama = _span(sr_dt, part, YAMA[wd], tz)
    gul = _span(sr_dt, part, GULIKA[wd], tz)
    abh_a, abh_b = sr_dt + muhurta * 7, sr_dt + muhurta * 8
    bm_a, bm_b = sr_dt - timedelta(minutes=96), sr_dt - timedelta(minutes=48)
    # Abhijit is not observed on Wednesday (traditional)
    abhijit = None if wd == 3 else {"start": _fmt(abh_a), "end": _fmt(abh_b)}

    return {
        "date": day.isoformat(),
        "place": {"lat": lat, "lon": lon, "tz": tz_name},
        "convention": {"ayanamsa": "Lahiri (Chitrapaksha)", "method": "Drik ganita (Swiss Ephemeris)",
                       "sunrise": "centre of disc" if center_disc else "upper limb, with refraction",
                       "ayanamsa_value": round(A.ayanamsa(sr), 4)},
        "vara": {"number": wd, "name": N.pick(N.VARA_EN, N.VARA_KN, wd, lang)},
        "samvatsara": samvat,
        "saka_year": saka,
        "masa": (N.pick(N.MASA_EN, N.MASA_KN, month_idx, lang)),
        "adhika_masa": adhika,
        "ritu": N.pick(N.RITU_EN, N.RITU_KN, ritu_i, lang),
        "ayana": ayana,
        "tithi": tithis,
        "nakshatra": naks,
        "yoga": yogas,
        "karana": karanas,
        "sun_rasi": N.pick(N.RASI_EN, N.RASI_KN, sun_rasi, lang),
        "moon_rasi": N.pick(N.RASI_EN, N.RASI_KN, moon_rasi, lang),
        "sunrise": _fmt(sr_dt), "sunset": _fmt(ss_dt), "next_sunrise": _fmt(srn_dt),
        "dinamana_hours": round(din.total_seconds() / 3600, 3),
        "moonrise": _fmt(A.from_jd(mr["rise"], tz)) if mr.get("rise") else None,
        "moonset": _fmt(A.from_jd(mr["set"], tz)) if mr.get("set") else None,
        "rahu_kala": rahu,
        "yamaganda": yama,
        "gulika": gul,
        "abhijit_muhurta": abhijit,
        "brahma_muhurta": {"start": _fmt(bm_a), "end": _fmt(bm_b)},
        "choghadiya": {"day": _choghadiya(sr_dt, ss_dt, CHOG_DAY[wd]),
                       "night": _choghadiya(ss_dt, srn_dt, CHOG_NIGHT[wd])},
        "moon_rasis": moon_rasis, "panchaka": {"paksha": pk, "masa": mk}, "yogini_direction": yogini,
        "gowri": {"day": _gowri(sr_dt, ss_dt, _GW_DAY, wd), "night": _gowri(ss_dt, srn_dt, _GW_NIGHT, wd)},
        "system": system,
        "varjyam": varjyam,
        "amrita_kala": amrita,
        "dinamana_ghati": ghati_pala(ss_dt, sr_dt),
        "ratrimana_ghati": ghati_pala(sr_dt + (srn_dt - ss_dt), sr_dt),
    }
