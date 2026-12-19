"""Month calendar, festivals and an *indicative* muhurta day-finder.

Festival dates here use the tithi prevailing at sunrise (Smarta, amanta months), which is right for
many festivals but not all: Janmashtami, Deepavali, Shivaratri, Pradosha etc. follow madhyahna /
pradosha / nishita rules, so these are labelled approximate in the API.
"""
from datetime import date, datetime, timedelta
from functools import lru_cache
from zoneinfo import ZoneInfo

import astro as A
import names as N
import panchang as P
import ssmodel as SS

# (masa index 0=Chaitra, tithi 1..30) -> (English, Kannada)
FESTIVALS = {
    (0, 1): ("Ugadi (Yugadi)", "ಯುಗಾದಿ"),
    (1, 3): ("Akshaya Tritiya", "ಅಕ್ಷಯ ತೃತೀಯ"),
    (1, 14): ("Narasimha Jayanti", "ನರಸಿಂಹ ಜಯಂತಿ"),
    (1, 15): ("Buddha Purnima", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ"),
    (3, 15): ("Guru Purnima (Vyasa Purnima)", "ಗುರು ಪೂರ್ಣಿಮೆ"),
    (4, 5): ("Nagara Panchami", "ನಾಗರ ಪಂಚಮಿ"),
    (4, 15): ("Rakshabandhana / Upakarma", "ರಕ್ಷಾಬಂಧನ / ಉಪಾಕರ್ಮ"),
    (5, 3): ("Gowri Habba (Swarna Gowri Vrata)", "ಗೌರಿ ಹಬ್ಬ"),
    (5, 30): ("Mahalaya Amavasya", "ಮಹಾಲಯ ಅಮಾವಾಸ್ಯೆ"),
    (6, 1): ("Navaratri begins", "ನವರಾತ್ರಿ ಆರಂಭ"),
    (6, 9): ("Maha Navami (Ayudha Puja)", "ಮಹಾನವಮಿ / ಆಯುಧ ಪೂಜೆ"),
    (6, 10): ("Vijayadashami", "ವಿಜಯದಶಮಿ"),
    (6, 29): ("Naraka Chaturdashi", "ನರಕ ಚತುರ್ದಶಿ"),
    (7, 1): ("Bali Padyami", "ಬಲಿಪಾಡ್ಯಮಿ"),
    (7, 15): ("Karthika Purnima", "ಕಾರ್ತಿಕ ಪೂರ್ಣಿಮೆ"),
    (8, 11): ("Vaikuntha Ekadashi", "ವೈಕುಂಠ ಏಕಾದಶಿ"),
    (10, 7): ("Ratha Saptami", "ರಥ ಸಪ್ತಮಿ"),
    (11, 15): ("Holi (Kamadahana)", "ಹೋಳಿ / ಕಾಮದಹನ"),
}


# festivals decided by the tithi at madhyahna (midday), pradosha (sunset+1h) or nishita (midnight)
EVENING = {
    (0, 9): ("madhyahna", ("Sri Rama Navami", "ಶ್ರೀ ರಾಮನವಮಿ")),
    (5, 4): ("madhyahna", ("Ganesha Chaturthi", "ಗಣೇಶ ಚತುರ್ಥಿ")),
    (6, 30): ("pradosha", ("Deepavali Amavasya (Lakshmi Puja)", "ದೀಪಾವಳಿ ಅಮಾವಾಸ್ಯೆ (ಲಕ್ಷ್ಮೀ ಪೂಜೆ)")),
    (10, 29): ("nishita", ("Maha Shivaratri", "ಮಹಾ ಶಿವರಾತ್ರಿ")),
    (4, 23): ("nishita", ("Sri Krishna Janmashtami", "ಶ್ರೀ ಕೃಷ್ಣ ಜನ್ಮಾಷ್ಟಮಿ")),
}


def _tithi_at(jd: float, system: str = "ontikoppal") -> int:
    el = SS.elongation if system == "ontikoppal" else A.elongation
    return int(el(jd) // 12) + 1


@lru_cache(maxsize=2048)
def _day(day: date, lat: float, lon: float, tz: str, system: str = "ontikoppal"):
    return P.compute(day, lat, lon, tz, "en", system=system)


def _masa_index(en_name: str) -> int:
    return N.MASA_EN.index(en_name)


def sankranti_info(day: date, lat, lon, tz_name, system: str = "ontikoppal"):
    """(rasi index, local datetime, after_sunset) if the Sun enters a new sidereal rasi between this
    sunrise and the next; else None."""
    tz = ZoneInfo(tz_name)
    sr, ss = A.sunrise_sunset(day, lat, lon, tz)
    sr2, _ = A.sunrise_sunset(day + timedelta(days=1), lat, lon, tz)
    sun = SS.sun_lon if system == "ontikoppal" else (lambda j: A.lon(A.SUN, j))
    r1, r2 = A.rasi_of(sun(sr)), A.rasi_of(sun(sr2))
    if r1 == r2:
        return None
    target = r2 * 30.0
    lo, hi = sr, sr2
    for _ in range(45):
        mid = (lo + hi) / 2
        cur = sun(mid)
        # angular position relative to the boundary, wrapped to [-180, 180)
        if ((cur - target + 180) % 360) - 180 < 0:
            lo = mid
        else:
            hi = mid
    return r2, A.from_jd(hi, tz), hi > ss


def day_card(day: date, lat, lon, tz_name, lang="en", system="ontikoppal"):
    d = _day(day, lat, lon, tz_name, system)
    t = d["tithi"][0]
    tnum = t["number"]
    nak = d["nakshatra"][0]
    masa_i = _masa_index(d["masa"])
    tags = []
    kn = lang == "kn"
    if not d["adhika_masa"]:
        f = FESTIVALS.get((masa_i, tnum))
        if f:
            tags.append({"type": "festival", "name": f[1] if kn else f[0], "approx": True})
    if not d["adhika_masa"]:
        tz = ZoneInfo(tz_name)
        sr_jd, ss_jd = A.sunrise_sunset(day, lat, lon, tz)
        sr2_jd, _ = A.sunrise_sunset(day + timedelta(days=1), lat, lon, tz)
        for (m_i, want), (kind, names) in EVENING.items():
            if masa_i != m_i:
                continue
            if kind == "pradosha":
                t_jd = ss_jd + 1 / 24
            elif kind == "madhyahna":
                t_jd = (sr_jd + ss_jd) / 2
            else:
                t_jd = ss_jd + (sr2_jd - ss_jd) / 2
            if _tithi_at(t_jd, system) == want:
                tags.append({"type": "festival", "name": names[1] if kn else names[0],
                             "rule": kind, "approx": False})
    k = (tnum - 1) % 15 + 1
    if k == 11:
        tags.append({"type": "ekadashi", "name": "ಏಕಾದಶಿ" if kn else "Ekadashi"})
    if tnum == 30:
        tags.append({"type": "amavasya", "name": "ಅಮಾವಾಸ್ಯೆ" if kn else "Amavasya"})
    if tnum == 15:
        tags.append({"type": "purnima", "name": "ಹುಣ್ಣಿಮೆ" if kn else "Purnima"})
    if k == 13:
        tags.append({"type": "pradosha", "name": "ಪ್ರದೋಷ" if kn else "Pradosha (approx.)", "approx": True})
    if tnum == 19:  # Krishna chaturthi
        tags.append({"type": "sankashti", "name": "ಸಂಕಷ್ಟ ಚತುರ್ಥಿ" if kn else "Sankashta Chaturthi (approx.)",
                     "approx": True})
    sk = sankranti_info(day, lat, lon, tz_name, system)
    if sk is not None:
        ri, when, late = sk
        nm = N.pick(N.RASI_EN, N.RASI_KN, ri, lang)
        label = (("ಮಕರ ಸಂಕ್ರಾಂತಿ" if kn else "Makara Sankranti") if ri == 9
                 else (f"{nm} ಸಂಕ್ರಮಣ" if kn else f"{nm} Sankramana"))
        tags.append({"type": "sankranti", "name": label, "time": when.strftime("%H:%M"),
                     "after_sunset": late,
                     "note": ("Sankramana after sunset: punya kala is usually observed next day."
                              if late and not kn else None)})
    if kn:
        d = P.compute(day, lat, lon, tz_name, "kn", system=system)
        t, nak = d["tithi"][0], d["nakshatra"][0]
    return {
        "date": day.isoformat(), "weekday": d["vara"]["name"], "sunrise": d["sunrise"],
        "tithi": t["name"], "paksha": t.get("paksha"), "tithi_end": t["end"],
        "nakshatra": nak["name"], "nakshatra_end": nak["end"],
        "masa": d["masa"], "adhika_masa": d["adhika_masa"], "tags": tags,
    }


def month_calendar(year: int, month: int, lat, lon, tz_name, lang="en", system="ontikoppal"):
    d = date(year, month, 1)
    out = []
    while d.month == month:
        out.append(day_card(d, lat, lon, tz_name, lang, system))
        d += timedelta(days=1)
    return out


# ---- indicative muhurta ------------------------------------------------------------------------
def _events():
    import ref
    ev = {}
    for w in ref.WORKS:
        ev[w["key"]] = {"label": (w["en"], w["kn"]), "nak": set(w["nak"]), "masa": set(w["masa"] or range(12)),
                        "tithi": set(w["tithi"]), "vara": set(w["vara"]) | set(w["vara_mid"])}
    ev["vahana"] = {   # not tabulated in the book: classical indicative rules
        "label": ("Vehicle purchase (Vahana)", "ವಾಹನ ಖರೀದಿ"),
        "nak": {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 21, 22, 26}, "masa": set(range(12)),
        "tithi": {2, 3, 5, 7, 10, 11, 13, 15}, "vara": {1, 3, 4, 5}}
    return ev


# Muhurta rules for 21 works from the Ontikoppal panchanga's general-information pages (see ref.py).
EVENTS = _events()


ASTA_BLOCK = {"vivaha", "vadhupravesha", "upanayana", "griharambha", "griha_pravesha"}


def asta(day: date, tz_name: str):
    """Guru / Shukra asta (combust). Standard limits are Jupiter 11 deg and Venus 10 deg (8 deg retrograde), but the
    Ontikoppal book (Surya Siddhanta positions) shows narrower windows (about 8 and 6 deg), so each planet gets
    2 = inside both (treated as asta), 1 = only inside the standard limit (warn, confirm with the book), 0 = clear."""
    import astro as _A
    jd = _A.to_jd(datetime(day.year, day.month, day.day, 12, 0, tzinfo=ZoneInfo(tz_name)))
    su = _A.lon(_A.SUN, jd)
    out = {}
    for key, body, lim, core in (("guru", _A.JUPITER, 11.0, 8.0), ("shukra", _A.VENUS, 10.0, 6.5)):
        lo, sp = _A.lon_speed(body, jd)
        d = abs((lo - su + 180) % 360 - 180)
        if key == "shukra" and sp < 0:
            lim = 8.0
        out[key] = 2 if d < core else (1 if d < lim else 0)
    return out


def muhurta_days(event: str, start: date, end: date, lat, lon, tz_name, lang="en", system="ontikoppal"):
    cfg = EVENTS[event]
    results = []
    d = start
    while d <= end:
        c = _day(d, lat, lon, tz_name, system)
        masa_i = _masa_index(c["masa"])
        tnum = c["tithi"][0]["number"]
        nk = c["nakshatra"][0]["number"] - 1
        wd = c["vara"]["number"]
        k = (tnum - 1) % 15 + 1
        ok_masa = masa_i in cfg["masa"] and not c["adhika_masa"]
        ok_nak = nk in cfg["nak"]
        ok_tithi = k in cfg["tithi"] and tnum != 30
        ok_vara = wd in cfg["vara"]
        score = sum([ok_masa, ok_nak, ok_tithi, ok_vara])
        ast = asta(d, tz_name)
        blocked = event in ASTA_BLOCK and (ast["guru"] == 2 or ast["shukra"] == 2)
        if score >= 3 and ok_masa and not blocked:
            card = day_card(d, lat, lon, tz_name, lang)
            card["asta"] = ast
            card["match"] = {"month": ok_masa, "nakshatra": ok_nak, "tithi": ok_tithi, "weekday": ok_vara,
                             "score": score, "of": 4}
            card["rahu_kala"] = c["rahu_kala"]
            card["abhijit"] = c["abhijit_muhurta"]
            results.append(card)
        d += timedelta(days=1)
    return {"event": cfg["label"][1 if lang == "kn" else 0], "days": results,
            "disclaimer": "Indicative only: checks month, nakshatra, tithi and weekday, and skips Guru/Shukra asta for marriage, "
                          "upanayana and house works. Lagna shuddhi, "
                          "personal tara/chandra bala and local custom must be confirmed "
                          "with a qualified purohit."}
