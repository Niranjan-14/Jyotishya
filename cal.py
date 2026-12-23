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
    (1, 15): ("Buddha Purnima", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ"),
    (3, 15): ("Guru Purnima (Vyasa Purnima)", "ಗುರು ಪೂರ್ಣಿಮೆ"),
    (4, 15): ("Rakshabandhana / Upakarma", "ರಕ್ಷಾಬಂಧನ / ಉಪಾಕರ್ಮ"),
    (7, 1): ("Bali Padyami", "ಬಲಿಪಾಡ್ಯಮಿ"),
    (7, 15): ("Karthika Purnima", "ಕಾರ್ತಿಕ ಪೂರ್ಣಿಮೆ"),
    (8, 11): ("Gita Jayanti (Mokshada Ekadashi)", "ಗೀತಾ ಜಯಂತಿ (ಮೋಕ್ಷದಾ ಏಕಾದಶಿ)"),
    (9, 11): ("Vaikuntha Ekadashi", "ವೈಕುಂಠ ಏಕಾದಶಿ"),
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


def punya_note(ri, when, late, day, kn):
    """Sankranti punya kala from Muhurta Chintamani (Sankranti prakarana v.4-7): 16 ghatis (6 h 24 min) on each side of the entry;
    a night entry before midnight is observed in the afternoon of that day, after midnight in the forenoon of the next day;
    Makara after sunset is observed only on the next day, Karka before sunrise only on the previous day (the day it falls in)."""
    d16 = timedelta(hours=6, minutes=24)
    a, b = (when - d16), (when + d16)
    fm = lambda x: x.strftime("%H:%M") + ("" if x.date() == when.date() else (" (" + x.strftime("%d %b") + ")"))
    after_midnight = when.date() > day
    nxt = (day + timedelta(days=1)).strftime("%d %b")
    if not late:
        return (f"ಪುಣ್ಯಕಾಲ: ಸಂಕ್ರಮಣದ ಮೊದಲು ಮತ್ತು ನಂತರ ತಲಾ 16 ಘಟಿಕೆ ({fm(a)} ರಿಂದ {fm(b)}); ಹಗಲಿನ ಭಾಗದಲ್ಲಿ ಸ್ನಾನ ದಾನ." if kn
                else f"Punya kala: 16 ghatis before and after the entry ({fm(a)} to {fm(b)}); do snana and dana in the daytime part.")
    if ri == 9:        # Makara after sunset
        return (f"ಸಂಕ್ರಮಣ ಸೂರ್ಯಾಸ್ತದ ನಂತರ: ಮಕರ ಸಂಕ್ರಮಣದಲ್ಲಿ ಸ್ನಾನ ದಾನ ಮರುದಿನ ({nxt}) ಮಾತ್ರ." if kn
                else f"Entry after sunset: for Makara, snana and dana are done on the next day ({nxt}) only.")
    if after_midnight and ri == 3:   # Karka after midnight
        return ("ಕರ್ಕ ಸಂಕ್ರಮಣ ಮಧ್ಯರಾತ್ರಿಯ ನಂತರ ಸೂರ್ಯೋದಯದ ಮೊದಲು: ಪುಣ್ಯಕಾಲ ಹಿಂದಿನ ದಿನ ಮಾತ್ರ (ಮರುದಿನ ಇಲ್ಲ)." if kn
                else "Karka entry after midnight and before sunrise: punya kala belongs to this day only, not the next.")
    if after_midnight:
        return (f"ಸಂಕ್ರಮಣ ಮಧ್ಯರಾತ್ರಿಯ ನಂತರ: ಮರುದಿನ ({nxt}) ಪೂರ್ವಾಹ್ನ ಅಂದರೆ ಹಗಲಿನ ಮೊದಲ ಅರ್ಧದಲ್ಲಿ ಸ್ನಾನ ದಾನ." if kn
                else f"Entry after midnight: snana and dana in the first half of the day ({nxt}), before noon.")
    return ("ಸಂಕ್ರಮಣ ಮಧ್ಯರಾತ್ರಿಯ ಮೊದಲು: ಅದೇ ದಿನದ ಹಗಲಿನ ಎರಡನೇ ಅರ್ಧದಲ್ಲಿ (ಮಧ್ಯಾಹ್ನದ ನಂತರ) ಸ್ನಾನ ದಾನ." if kn
            else "Entry before midnight: snana and dana in the second half of this day (after noon).")


K15 = lambda n: n


def _sun_tithi(day: date, lat, lon, tz_name, system):
    return _day(day, lat, lon, tz_name, system)["tithi"][0]["number"]


def _ekadashi_tags(day: date, tnum: int, lat, lon, tz_name, kn, system):
    """Ekadashi days, Smarta default (Dharma Sindhu) with the Ontikoppal practice where it differs:
    - Ekadashi at sunrise on one day only: that day.
    - Ekadashi at two sunrises: the first day for Smartas, but if the first day's Ekadashi is touched by Dashami at
      arunodaya (4 ghatis before sunrise) everyone fasts on the second day.
    - Dwadashi lost (Dashami at one sunrise, Ekadashi the next, Trayodashi after): Smartas fast the first day
      (Ekadashi begins in its forenoon, so that Dwadashi remains for parana); Vaishnavas the second day.
    - Ekadashi begins after one sunrise and ends before the next: the Dwadashi day."""
    K = lambda n: (n - 1) % 15 + 1
    D1 = timedelta(days=1)
    st = lambda x: K(_sun_tithi(x, lat, lon, tz_name, system))
    k, prev, nxt = K(tnum), st(day - D1), st(day + D1)
    tz = ZoneInfo(tz_name)
    nm = "ಏಕಾದಶಿ" if kn else "Ekadashi"
    T = lambda en, kk: kk if kn else en

    def viddha_aruno(dd):
        sr, _ = A.sunrise_sunset(dd, lat, lon, tz)
        return K(_tithi_at(sr - 96 / 1440, system)) == 10

    def tag(kind, suffix_en, suffix_kn, note_en, note_kn):
        return [{"type": kind, "name": nm + (suffix_kn if kn else suffix_en), "note": note_kn if kn else note_en}]

    if k == 11 and prev != 11:                       # first sunrise-day of this Ekadashi
        if nxt == 11:                                # two sunrises
            if viddha_aruno(day):
                return []                            # all fast tomorrow
            return tag("ekadashi", "", "",
                       "Ekadashi touches two sunrises: Smartas fast today; Vaishnavas tomorrow.",
                       "ಏಕಾದಶಿ ಎರಡು ಸೂರ್ಯೋದಯಗಳನ್ನು ಮುಟ್ಟಿದೆ: ಸ್ಮಾರ್ತರಿಗೆ ಇಂದು, ವೈಷ್ಣವರಿಗೆ ನಾಳೆ.")
        if prev == 10 and nxt == 13:                 # Dwadashi lost: Smartas took the day before
            return tag("ekadashi_vaishnava", " (Vaishnava day)", " (ವೈಷ್ಣವ)",
                       "Dwadashi touches no sunrise: Smartas fasted yesterday; Vaishnavas fast today.",
                       "ದ್ವಾದಶಿ ಯಾವ ಸೂರ್ಯೋದಯವನ್ನೂ ಮುಟ್ಟಿಲ್ಲ: ಸ್ಮಾರ್ತರು ನಿನ್ನೆ ಉಪವಾಸ, ವೈಷ್ಣವರಿಗೆ ಇಂದು.")
        return tag("ekadashi", "", "", None, None)
    if k == 11 and prev == 11:                       # second sunrise
        if viddha_aruno(day - D1):
            return tag("ekadashi", "", "",
                       "Yesterday's Ekadashi was touched by Dashami at arunodaya: everyone fasts today.",
                       "ನಿನ್ನೆಯ ಏಕಾದಶಿಯನ್ನು ಅರುಣೋದಯದಲ್ಲಿ ದಶಮಿ ಮುಟ್ಟಿದೆ: ಎಲ್ಲರಿಗೂ ಇಂದು ಉಪವಾಸ.")
        return tag("ekadashi_vaishnava", " (Vaishnava day)", " (ವೈಷ್ಣವ)",
                   "Ekadashi touches two sunrises: Smartas fasted yesterday; Vaishnavas fast today.",
                   "ಏಕಾದಶಿ ಎರಡು ಸೂರ್ಯೋದಯಗಳನ್ನು ಮುಟ್ಟಿದೆ: ಸ್ಮಾರ್ತರಿಗೆ ನಿನ್ನೆ, ವೈಷ್ಣವರಿಗೆ ಇಂದು.")
    if k == 10 and nxt == 11 and st(day + 2 * D1) == 13:
        # Dashami at this sunrise, Ekadashi at the next, Trayodashi after: Dwadashi lost
        return tag("ekadashi", " (Smarta)", " (ಸ್ಮಾರ್ತ)",
                   "Ekadashi begins today and Dwadashi touches no sunrise: Smartas fast today; Vaishnavas tomorrow.",
                   "ಏಕಾದಶಿ ಇಂದು ಆರಂಭ, ದ್ವಾದಶಿ ಯಾವ ಸೂರ್ಯೋದಯವನ್ನೂ ಮುಟ್ಟಿಲ್ಲ: ಸ್ಮಾರ್ತರಿಗೆ ಇಂದು, ವೈಷ್ಣವರಿಗೆ ನಾಳೆ.")
    if k == 12 and prev == 10:                       # Ekadashi between two sunrises
        return tag("ekadashi", " (on Dwadashi)", " (ದ್ವಾದಶಿ ದಿನ)",
                   "Ekadashi touches no sunrise and is spoiled by Dashami: the fast is taken on the Dwadashi day.",
                   "ಏಕಾದಶಿ ಸೂರ್ಯೋದಯವನ್ನು ಮುಟ್ಟಿಲ್ಲ, ದಶಮಿಯಿಂದ ವಿದ್ಧ: ಉಪವಾಸ ದ್ವಾದಶಿ ದಿನ.")
    return []


def _chandrodaya_chaturdashi(day, lat, lon, tz_name, system):
    """Tithi number at the moonrise that falls before sunrise of `day` (Krishna Chaturdashi moon rises in the small hours)."""
    tz = ZoneInfo(tz_name)
    mr = A.moonrise_moonset(day, lat, lon, tz)["rise"]
    sr, _ = A.sunrise_sunset(day, lat, lon, tz)
    if mr is None or mr > sr:
        return None
    return _tithi_at(mr, system)


def _naraka_tag(day, lat, lon, tz_name, kn, system):
    """Naraka Chaturdashi (Dharma Sindhu, Ashwina Krishna Chaturdashi): oil bath on the day Chaturdashi is present at
    moonrise (chandrodaya, before sunrise); if both days have it, the first; if neither, the day with Chaturdashi at sunrise."""
    f = lambda d: _chandrodaya_chaturdashi(d, lat, lon, tz_name, system) == 29
    pick = False
    if f(day) and not f(day - timedelta(days=1)):
        pick = True
    elif not f(day) and not f(day - timedelta(days=1)) and not f(day + timedelta(days=1)):
        pick = _sun_tithi(day, lat, lon, tz_name, system) == 29
    if not pick:
        return []
    d = _day(day, lat, lon, tz_name, system)
    if d["adhika_masa"] or _masa_index(d["masa"]) != 6:
        return []
    return [{"type": "festival", "name": "ನರಕ ಚತುರ್ದಶಿ" if kn else "Naraka Chaturdashi", "rule": "chandrodaya", "approx": False,
             "note": ("ಚಂದ್ರೋದಯದಲ್ಲಿ ಚತುರ್ದಶಿ ಇರುವ ದಿನ ಅಭ್ಯಂಗಸ್ನಾನ (ಅರುಣೋದಯ ಸಮಯ)." if kn
                      else "Oil bath (abhyanga snana) at moonrise/arunodaya on the day Chaturdashi is present then.")}]


def _is_vishti(jd, system):
    el = SS.elongation(jd) if system == "ontikoppal" else A.elongation(jd)
    n = int(el // 6)
    return 1 <= n <= 56 and (n - 1) % 7 == 6


def _holi_tag(day, lat, lon, tz_name, kn, system):
    """Holika Dahana (Dharma Sindhu): Phalguna Purnima present in pradosha (sunset + 3 muhurtas = 2h24m), free of Bhadra.
    If both days touch pradosha, the later; if only one, that day; if neither, the first day (Purnima at sunset)."""
    tz = ZoneInfo(tz_name)

    def pr(d):
        _, ss = A.sunrise_sunset(d, lat, lon, tz)
        a, b = _tithi_at(ss, system), _tithi_at(ss + 2.4 / 24, system)
        return ss, (a == 15 or b == 15)
    ss0, c0 = pr(day)
    _, cp = pr(day - timedelta(days=1))
    _, cn = pr(day + timedelta(days=1))
    pick = False
    if c0:
        pick = not cn if True else False
        if cn:           # both days: later day
            pick = False
        if cp:           # this is the later of two days
            pick = True
    elif not cp and not cn:
        pick = _tithi_at(ss0, system) == 15
    if not pick:
        return []
    d = _day(day, lat, lon, tz_name, system)
    if d["adhika_masa"] or _masa_index(d["masa"]) != 11:
        return []
    bh = _is_vishti(ss0 + 0.5 / 24, system) or _is_vishti(ss0 + 2.4 / 24, system)
    note = None
    if bh:
        note = ("ಪ್ರದೋಷದಲ್ಲಿ ಭದ್ರೆ ಇದೆ: ಭದ್ರೆಯ ಮುಖವನ್ನು ಬಿಟ್ಟು ಅಥವಾ ಭದ್ರೆ ಮುಗಿದ ಮೇಲೆ ಹೋಳಿಕಾ ದಹನ." if kn
                else "Bhadra falls in pradosha: light Holika after Bhadra ends (avoid Bhadra's mukha).")
    return [{"type": "festival", "name": "ಹೋಳಿ / ಕಾಮದಹನ" if kn else "Holi (Holika Dahana)", "rule": "pradosha",
             "approx": False, "note": note}]


def _frac(jd0, jd1, want, system, step=10 / 1440):
    """Share of [jd0, jd1] during which the tithi number is in `want` (sampled)."""
    n = max(1, int((jd1 - jd0) / step))
    return sum(1 for i in range(n) if _tithi_at(jd0 + (i + 0.5) * (jd1 - jd0) / n, system) in want) / n


def _pradosha_day(day, lat, lon, tz_name, system, want, mul=1.0):
    """Days (D) whose pradosha window (sunset + 3 muhurtas = 2h24m) holds the tithis in `want`; returns overlap in hours."""
    tz = ZoneInfo(tz_name)
    _, ss = A.sunrise_sunset(day, lat, lon, tz)
    return _frac(ss, ss + 2.4 / 24, want, system) * 2.4


def _vrata_tags(day, lat, lon, tz_name, kn, system):
    out = []
    d = _day(day, lat, lon, tz_name, system)
    if d["adhika_masa"]:
        return out
    tz = ZoneInfo(tz_name)
    mi = _masa_index(d["masa"])
    D1 = timedelta(days=1)

    # Pradosha vrata (Trayodashi, shukla 13 / krishna 28): the day with more of Trayodashi in pradosha; equal -> later day;
    # neither -> later day.
    for want in ({13}, {28}):
        # Ontikoppal: the tithi must be present at sunset (start of pradosha); if it is at sunset on both days the later;
        # if on neither, the day with more of it in pradosha (later when equal)
        def ps(x):
            _, ss_ = A.sunrise_sunset(x, lat, lon, tz)
            return _tithi_at(ss_, system) in want
        ov = {x: _pradosha_day(x, lat, lon, tz_name, system, want) for x in (day - D1, day, day + D1)}
        here, prev_, next_ = ps(day), ps(day - D1), ps(day + D1)
        if here or prev_ or next_:
            pick = here and not next_
        else:
            a, p, n = ov[day], ov[day - D1], ov[day + D1]
            pick = a > 0 and not (n > 0 and n >= a) and not (p > 0 and p > a)
        if pick:
            out.append({"type": "pradosha", "name": "ಪ್ರದೋಷ" if kn else "Pradosha", "rule": "pradosha", "approx": False})

    # Sankashta Chaturthi: Krishna Chaturthi (19) at moonrise of the evening; both days -> first (Chaturthi is purva-viddha).
    def mr_t(x):
        m = A.moonrise_moonset(x, lat, lon, tz)["rise"]
        _, ss = A.sunrise_sunset(x, lat, lon, tz)
        return None if m is None or m < ss else _tithi_at(m, system)
    f = lambda x: mr_t(x) == 19
    if (f(day) and not f(day - D1)) or (not (f(day) or f(day - D1) or f(day + D1)) and
                                         _sun_tithi(day, lat, lon, tz_name, system) == 19):
        out.append({"type": "sankashti", "name": "ಸಂಕಷ್ಟ ಚತುರ್ಥಿ" if kn else "Sankashta Chaturthi", "rule": "chandrodaya",
                    "approx": False})

    # Nagara Panchami (Shravana shukla Panchami): the day whose daytime holds Panchami for 3+ muhurtas; both -> later.
    if mi == 4:
        def pd(x):
            sr, ss = A.sunrise_sunset(x, lat, lon, tz)
            return _frac(sr, ss, {5}, system) * (ss - sr) * 24 / ((ss - sr) * 24 / 15)   # in muhurtas
        a, p, n = pd(day), pd(day - D1), pd(day + D1)
        if a > 0:
            ok = a >= 3
            okp, okn = p >= 3, n >= 3
            if ok and not okn:
                pick = True
            elif ok and okn:
                pick = False            # later day wins
            else:
                pick = a >= p and a > n  # neither has 3 muhurtas: the larger share
            if ok and okp:
                pick = True            # this is the later of two
            if pick:
                out.append({"type": "festival", "name": "ನಾಗರ ಪಂಚಮಿ" if kn else "Nagara Panchami", "rule": "panchami",
                            "approx": False})
    return out


def _nak_at(jd, system):
    lon = SS.moon_lon(jd) if system == "ontikoppal" else A.moon_lon(jd)
    return int(lon // (360 / 27))


def _festival_rules(day, lat, lon, tz_name, kn, system, masa_i):
    """Dharma Sindhu rules for Gowri Tritiya, Maha Ashtami, Maha Navami, Vijayadashami, Ratha Saptami."""
    tz = ZoneInfo(tz_name)
    D1 = timedelta(days=1)
    st = lambda x: _sun_tithi(x, lat, lon, tz_name, system)
    out = []

    def add(en, kn_, rule, note=None):
        out.append({"type": "festival", "name": kn_ if kn else en, "rule": rule, "approx": False, "note": note})

    sr, ss = A.sunrise_sunset(day, lat, lon, tz)
    if masa_i == 5:   # Bhadrapada shukla Tritiya: the later sunrise day that holds Tritiya (even a muhurta); if no sunrise holds it, the Dwadashi-style Dwitiya-joined day
        if (st(day) == 3 and st(day + D1) != 3) or (st(day) == 2 and st(day + D1) == 4):
            add("Gowri Habba (Swarna Gowri Vrata)", "ಗೌರಿ ಹಬ್ಬ", "tritiya")
    if masa_i == 5:   # Mahalaya Amavasya: shraddha rule - Amavasya in aparahna (4th fifth); larger share, first day if equal
        def apf(x):
            r, s_ = A.sunrise_sunset(x, lat, lon, tz)
            part = (s_ - r) / 5
            return _frac(r + part * 3, r + part * 4, {30}, system)
        f0, fp, fn = apf(day), apf(day - D1), apf(day + D1)
        if f0 > 0:
            hit = f0 > fp and f0 >= fn
        else:
            hit = fp == 0 and fn == 0 and st(day) == 30 and st(day - D1) != 30
        if hit:
            add("Mahalaya Amavasya", "ಮಹಾಲಯ ಅಮಾವಾಸ್ಯೆ", "aparahna")
    if masa_i == 11:   # Ugadi when no sunrise holds Pratipada: the day with Pratipada in daytime (Dharma Sindhu, as for Navaratri)
        if st(day) == 30 and st(day + D1) == 2 and _frac(sr, ss, {1}, system) > 0:
            add("Ugadi (Yugadi)", "ಯುಗಾದಿ", "pratipada")
    if masa_i in (5, 6):   # Sharannavaratri / Ghatasthapana: Ashwayuja shukla Pratipada at sunrise (first day); if no sunrise holds it, the day with Pratipada in daytime
        sdt = st(day)
        if masa_i == 6 and sdt == 1 and st(day - D1) != 1:
            add("Navaratri begins (Ghatasthapana)", "ನವರಾತ್ರಿ ಆರಂಭ (ಘಟಸ್ಥಾಪನೆ)", "pratipada")
        elif sdt != 1 and st(day - D1) != 1 and st(day + D1) != 1 and st(day + D1) == 2 and sdt in (30, 15):
            if masa_i == 5 and sdt == 30 and _frac(sr, ss, {1}, system) > 0:
                add("Navaratri begins (Ghatasthapana)", "ನವರಾತ್ರಿ ಆರಂಭ (ಘಟಸ್ಥಾಪನೆ)", "pratipada")
    if masa_i == 6:
        if st(day) == 8 and st(day + D1) != 8:          # Maha Ashtami: Ashtami at sunrise, with Navami (the later day if both)
            add("Durgashtami (Maha Ashtami)", "ದುರ್ಗಾಷ್ಟಮಿ (ಮಹಾಷ್ಟಮಿ)", "ashtami")
        # Maha Navami: Navami at sunrise (Ontikoppal), the first such day
        if st(day) == 9 and st(day - D1) != 9:
            add("Maha Navami (Ayudha Puja)", "ಮಹಾನವಮಿ / ಆಯುಧ ಪೂಜೆ", "navami")
        # Vijayadashami: Dashami in aparahna (4th fifth of the day); both days -> the day with Shravana, else the first; one day -> that day
        def ap(x):
            r, s_ = A.sunrise_sunset(x, lat, lon, tz)
            part = (s_ - r) / 5
            a, b = r + part * 3, r + part * 4
            fr = _frac(a, b, {10}, system)
            shr = _nak_at((a + b) / 2, system) == 21
            return fr, shr
        a, p, n = ap(day), ap(day - D1), ap(day + D1)
        pick = False
        if a[0] > 0:
            if p[0] > 0:     # today is the later of two days
                pick = (a[1] and not p[1])
            elif n[0] > 0:   # tomorrow also: first day unless only tomorrow has Shravana
                pick = not (n[1] and not a[1])
            else:
                pick = True
        elif p[0] == 0 and n[0] == 0 and st(day) == 10 and st(day - D1) != 10:
            pick = True
        if pick:
            add("Vijayadashami", "ವಿಜಯದಶಮಿ", "aparahna")
    if masa_i == 1:   # Narasimha Jayanti: Chaturdashi at sunset; both days or neither -> the later day
        def at_ss(x):
            r, s_ = A.sunrise_sunset(x, lat, lon, tz)
            return _tithi_at(s_ - 1 / 1440, system) == 14
        if at_ss(day) and not at_ss(day + D1):
            add("Narasimha Jayanti", "ನರಸಿಂಹ ಜಯಂತಿ", "sunset")
        elif (not at_ss(day) and not at_ss(day - D1) and st(day) == 14) or (not at_ss(day) and not at_ss(day + D1) and st(day) == 13 and st(day + D1) == 15):
            add("Narasimha Jayanti", "ನರಸಿಂಹ ಜಯಂತಿ", "sunset")
        # Akshaya Tritiya (yugadi): Tritiya in the forenoon; on two days -> the first if it holds 3+ muhurtas of the forenoon, else the second
        def fore(x):
            r, s_ = A.sunrise_sunset(x, lat, lon, tz)
            mid = (r + s_) / 2
            return _frac(r, mid, {3}, system) * (mid - r) / ((s_ - r) / 15)   # muhurtas of Tritiya in the forenoon
        f0, fp, fn = fore(day), fore(day - D1), fore(day + D1)
        pick = False
        if f0 > 0:
            if fp > 0:        # today is the second of two days
                pick = fp < 3
            elif fn > 0:      # tomorrow also holds Tritiya in the forenoon
                pick = f0 >= 3
            else:
                pick = True
        elif fp == 0 and fn == 0 and st(day) == 3:
            pick = True
        if pick:
            add("Akshaya Tritiya", "ಅಕ್ಷಯ ತೃತೀಯ", "purvahna")
    if masa_i == 10:   # Magha shukla Saptami: Saptami at arunodaya (sunrise - 4 ghatis); both days -> first
        def aru(x):
            r, _ = A.sunrise_sunset(x, lat, lon, tz)
            return _tithi_at(r - 96 / 1440, system) == 7
        def aru_t(x):
            r, _ = A.sunrise_sunset(x, lat, lon, tz)
            return _tithi_at(r - 96 / 1440, system)
        kshaya = not (aru(day) or aru(day - D1) or aru(day + D1)) and aru_t(day) == 6 and aru_t(day + D1) == 8
        if (aru(day) and not aru(day - D1)) or kshaya:
            add("Ratha Saptami", "ರಥ ಸಪ್ತಮಿ", "arunodaya")
    return out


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
        D1 = timedelta(days=1)

        def win(x, kind):
            sr_, ss_ = A.sunrise_sunset(x, lat, lon, tz)
            sr2_, _ = A.sunrise_sunset(x + D1, lat, lon, tz)
            if kind == "pradosha":
                return ss_, ss_ + 2.4 / 24
            if kind == "madhyahna":
                p = (ss_ - sr_) / 5
                return sr_ + 2 * p, sr_ + 3 * p
            mid = ss_ + (sr2_ - ss_) / 2
            return mid - 0.6 / 24, mid + 0.6 / 24

        def score(x, kind, want):
            a_, b_ = win(x, kind)
            mid_ = (a_ + b_) / 2
            return (_tithi_at(mid_, system) == want), _frac(a_, b_, {want}, system)

        for (m_i, want), (kind, names) in EVENING.items():
            if masa_i != m_i:
                continue
            q, ov = score(day, kind, want)
            qp, ovp = score(day - D1, kind, want)
            qn, ovn = score(day + D1, kind, want)
            pick = False
            if q:
                pick = not (qp and ovp >= ov) and not (qn and ovn > ov)     # both days: the larger share, the first if equal
            elif not (qp or qn) and K15(_sun_tithi(day, lat, lon, tz_name, system)) == K15(want) \
                    and _sun_tithi(day - D1, lat, lon, tz_name, system) != want:
                pick = True                                                    # the tithi touches neither night/noon: the sunrise day
            if pick:
                tags.append({"type": "festival", "name": names[1] if kn else names[0],
                             "rule": kind, "approx": False})
    k = (tnum - 1) % 15 + 1
    tags.extend(_ekadashi_tags(day, tnum, lat, lon, tz_name, kn, system))
    tags.extend(_naraka_tag(day, lat, lon, tz_name, kn, system))
    tags.extend(_holi_tag(day, lat, lon, tz_name, kn, system))
    if tnum == 30:
        tags.append({"type": "amavasya", "name": "ಅಮಾವಾಸ್ಯೆ" if kn else "Amavasya"})
    if tnum == 15:
        tags.append({"type": "purnima", "name": "ಹುಣ್ಣಿಮೆ" if kn else "Purnima"})
    tags.extend(_vrata_tags(day, lat, lon, tz_name, kn, system))
    if not d["adhika_masa"]:
        tags.extend(_festival_rules(day, lat, lon, tz_name, kn, system, masa_i))
    sk = sankranti_info(day, lat, lon, tz_name, system)
    if sk is not None:
        ri, when, late = sk
        nm = N.pick(N.RASI_EN, N.RASI_KN, ri, lang)
        label = (("ಮಕರ ಸಂಕ್ರಾಂತಿ" if kn else "Makara Sankranti") if ri == 9
                 else (f"{nm} ಸಂಕ್ರಮಣ" if kn else f"{nm} Sankramana"))
        tags.append({"type": "sankranti", "name": label, "time": when.strftime("%H:%M"),
                     "after_sunset": late,
                     "note": punya_note(ri, when, late, day, kn)})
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
                        "tithi": set(w["tithi"]), "vara": set(w["vara"]) | set(w["vara_mid"]),
                        "lagna": set(w["lagna"]), "lagna_mid": set(w["lagna_mid"])}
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


# ---- personal (janma nakshatra / rasi) checks: Tara Bala and Chandra Bala ----
PERSONAL = {"namakarana", "griha_pravesha"}
TARA_EN = ["Janma", "Sampat", "Vipat", "Kshema", "Pratyari", "Sadhaka", "Vadha", "Maitra", "Parama Mitra"]
TARA_KN = ["ಜನ್ಮ", "ಸಂಪತ್", "ವಿಪತ್", "ಕ್ಷೇಮ", "ಪ್ರತ್ಯರಿ", "ಸಾಧಕ", "ವಧ", "ಮೈತ್ರ", "ಪರಮಮಿತ್ರ"]
TARA_OK = {2, 4, 6, 8, 9}                 # Sampat, Kshema, Sadhaka, Maitra, Parama Mitra (Janma 1 is held back)
CHANDRA_OK = {1, 3, 6, 7, 10, 11}          # houses from the janma rasi
CHANDRA_SHUKLA = {2, 5, 9}                 # accepted only in the bright fortnight


def rasi_of(nak: int, pada: int | None):
    """0-based rasi of a janma nakshatra (0-based) and pada 1..4; None if the star spans two rasis and pada is unknown."""
    a, b = (nak * 4) // 9, (nak * 4 + 3) // 9
    if pada:
        return (nak * 4 + pada - 1) // 9
    return a if a == b else None


def _segments(c, key, endkey, valkey, d, tz_name):
    tz = ZoneInfo(tz_name)
    sh, sm = map(int, c["sunrise"].split(":"))
    t0 = datetime(d.year, d.month, d.day, sh, sm, tzinfo=tz)
    eh, em = map(int, c["sunset"].split(":"))   # ceremonies are held by day: sunrise to sunset
    t1 = datetime(d.year, d.month, d.day, eh, em, tzinfo=tz)
    out, cur = [], t0
    for e in c[key]:
        end = min(datetime.fromisoformat(e["end_iso"]), t1)
        if end > cur:
            out.append((cur, end, e[valkey]))
            cur = end
        if cur >= t1:
            break
    return out


def _cut(spans, bads):
    """Remove the bad (start, end) intervals from the (start, end, *extra) spans."""
    for b0, b1 in bads:
        nxt = []
        for sp in spans:
            s, e = sp[0], sp[1]
            if b1 <= s or b0 >= e:
                nxt.append(sp)
                continue
            if b0 > s:
                nxt.append((s, b0) + tuple(sp[2:]))
            if b1 < e:
                nxt.append((b1, e) + tuple(sp[2:]))
        spans = nxt
    return spans


BAD_YOGA = {1, 17, 19, 27}   # Vishkambha, Vyatipata, Parigha, Vaidhriti (book: avoid for all auspicious works)


def personal_windows(c, d, tz_name, pnak, prasi, lang="en", allowed_nak=None, rahu=None,
                     event=None, lat=None, lon=None, jlagna=None, cfg=None, tara_set=None):
    """Hours of the day when every check passes for this person: Tara Bala, Chandra Bala, allowed star, no bad yoga,
    no Vishti karana, outside Rahu Kala / Yamaganda / Varjyam / eclipse and sutak, then lagna and house shuddhi."""
    import shuddhi
    shukla = c["tithi"][0]["paksha"] == "Shukla"
    kn = lang == "kn"
    tz = ZoneInfo(tz_name)
    ns = _segments(c, "nakshatra", "end_iso", "number", d, tz_name)
    rs = _segments(c, "moon_rasis", "end_iso", "rasi_no", d, tz_name)
    ys = _segments(c, "yoga", "end_iso", "number", d, tz_name)
    ks = _segments(c, "karana", "end_iso", "name", d, tz_name)
    ts = _segments(c, "tithi", "end_iso", "number", d, tz_name)
    base = []
    for a0, a1, nno in ns:
        if allowed_nak is not None and (nno - 1) not in allowed_nak:
            continue
        tara = ((nno - 1 - pnak) % 27) % 9 + 1
        if tara not in (tara_set or TARA_OK):
            continue
        for b0, b1, rno in rs:
            house = (rno - 1 - prasi) % 12 + 1
            if house not in CHANDRA_OK and not (shukla and house in CHANDRA_SHUKLA):
                continue
            s, e = max(a0, b0), min(a1, b1)
            if e > s:
                base.append((s, e, tara, house, nno))
    ok_t = cfg["tithi"] if cfg else None
    bads = [(t0, t1) for t0, t1, tn in ts if ok_t is not None and (tn == 30 or (tn - 1) % 15 + 1 not in ok_t)]
    bads += [(y0, y1) for y0, y1, yn in ys if yn in BAD_YOGA] + [(k0, k1) for k0, k1, kn_ in ks if "Vishti" in kn_]
    for key in ("rahu_kala", "yamaganda"):
        if c.get(key):
            bads.append((datetime.fromisoformat(c[key]["start_iso"]), datetime.fromisoformat(c[key]["end_iso"])))
    for v in c.get("varjyam") or []:
        bads.append((datetime.fromisoformat(v["start_iso"]), datetime.fromisoformat(v["end_iso"])))
    for e0, e1 in shuddhi.eclipse_spans(d.year, lat, lon):
        bads.append((e0.astimezone(tz), e1.astimezone(tz)))
    if event == "namakarana":   # before mid-day (Drik Panchang)
        sr, ss = ns[0][0] if ns else None, ns[-1][1] if ns else None
        if sr and ss:
            mid = sr + (ss - sr) / 2
            bads.append((mid, ss + timedelta(hours=1)))
    base = _cut(base, bads)
    if lat is not None and event in PERSONAL:
        allowed_l = set(cfg["lagna"]) | set(cfg.get("lagna_mid", ()))
        bad_l = set()
        if event == "griha_pravesha":   # entry lagna must not be the 8th from the owner's janma rasi / lagna
            bad_l = {(prasi + 7) % 12} | ({(jlagna + 7) % 12} if jlagna is not None else set())
        lw = shuddhi.lagna_windows(event, [(b[0], b[1]) for b in base], lat, lon, allowed_l, bad_l)
    else:
        lw = [(b[0], b[1], None, ('A', 0)) for b in base]
    wins = []
    for s, e, lag, score in lw:
        mid = s + (e - s) / 2
        src = next(b for b in base if b[0] <= mid <= b[1])
        wins.append({"start": s.strftime("%H:%M"), "end": e.strftime("%H:%M"),
                     "start_iso": s.isoformat(), "end_iso": e.isoformat(),
                     "tara": (TARA_KN if kn else TARA_EN)[src[2] - 1], "tara_no": src[2],
                     "chandra_house": src[3], "moon_nakshatra": src[4],
                     "lagna": None if lag is None else N.pick(N.RASI_EN, N.RASI_KN, lag, lang), "grade": score[0], "score": score[1]})
    wins.sort(key=lambda w: (w["grade"], -w["score"], w["start"]))
    return wins


def general_windows(c, d, tz_name, event, lat, lon, cfg, lang="en"):
    """Rising-sign (lagna) hours for a work that is not personalised: the allowed stars and tithis, no bad yoga, Vishti, Rahu Kala,
    Yamaganda, Varjyam or eclipse, then the Ontikoppal lagna set with lagna and house shuddhi."""
    import shuddhi
    tz = ZoneInfo(tz_name)
    ns = _segments(c, "nakshatra", "end_iso", "number", d, tz_name)
    ys = _segments(c, "yoga", "end_iso", "number", d, tz_name)
    ks = _segments(c, "karana", "end_iso", "name", d, tz_name)
    ts = _segments(c, "tithi", "end_iso", "number", d, tz_name)
    base = [(a0, a1) for a0, a1, nno in ns if (nno - 1) in cfg["nak"]]
    bads = [(t0, t1) for t0, t1, tn in ts if tn == 30 or (tn - 1) % 15 + 1 not in cfg["tithi"]]
    bads += [(y0, y1) for y0, y1, yn in ys if yn in BAD_YOGA] + [(k0, k1) for k0, k1, kn_ in ks if "Vishti" in kn_]
    for key in ("rahu_kala", "yamaganda"):
        if c.get(key):
            bads.append((datetime.fromisoformat(c[key]["start_iso"]), datetime.fromisoformat(c[key]["end_iso"])))
    for v in c.get("varjyam") or []:
        bads.append((datetime.fromisoformat(v["start_iso"]), datetime.fromisoformat(v["end_iso"])))
    for e0, e1 in shuddhi.eclipse_spans(d.year, lat, lon):
        bads.append((e0.astimezone(tz), e1.astimezone(tz)))
    base = _cut(base, bads)
    allowed = set(cfg["lagna"]) | set(cfg.get("lagna_mid", ()))
    lw = shuddhi.lagna_windows(event, base, lat, lon, allowed, set())
    return [{"start": s.strftime("%H:%M"), "end": e.strftime("%H:%M"), "start_iso": s.isoformat(), "end_iso": e.isoformat(),
             "lagna": N.pick(N.RASI_EN, N.RASI_KN, lag, lang), "grade": sc[0], "score": sc[1]} for s, e, lag, sc in lw]


GURU_BEST = {2, 5, 7, 9, 11}    # Muhurta Chintamani (Upanayana, v.46; applied to the bride): Jupiter from the janma rasi
GURU_PUJA = {1, 3, 6, 10}       # acceptable only with Jupiter puja
GURU_AVOID = {4, 8, 12}         # condemned even with puja
SURYA_GOOD = {3, 6, 10, 11}     # Ontikoppal gochara table (Sun): the groom's Surya bala


def vivaha_pair(start, end, lat, lon, tz_name, lang, system, bride, groom, strict_tara=False):
    """Marriage days from the Ontikoppal vivaha table, filtered for a couple. bride / groom = (janma nakshatra 0..26, janma rasi 0..11).
    Guru bala (bride): Jupiter in 4 / 8 / 12 from her rasi removes the day; 1, 3, 6, 10 are kept with a 'puja' note.
    Surya bala (groom) is shown as support or caution. Tara and Chandra bala must hold for both, and only the hours they share are listed."""
    import shuddhi
    cfg = EVENTS["vivaha"]
    kn = lang == "kn"
    tz = ZoneInfo(tz_name)
    out, skipped = [], {"guru": 0, "hours": 0}
    d = start
    while d <= end:
        c = _day(d, lat, lon, tz_name, system)
        masa_i = _masa_index(c["masa"])
        tnum = c["tithi"][0]["number"]
        nk = c["nakshatra"][0]["number"] - 1
        k = (tnum - 1) % 15 + 1
        ok_masa = masa_i in cfg["masa"] and not c["adhika_masa"]
        score = sum([ok_masa, nk in cfg["nak"], k in cfg["tithi"] and tnum != 30, c["vara"]["number"] in cfg["vara"]])
        ast = asta(d, tz_name)
        if not (score >= 3 and ok_masa and not (ast["guru"] == 2 or ast["shukra"] == 2)):
            d += timedelta(days=1)
            continue
        pos, _ = shuddhi.sky(datetime(d.year, d.month, d.day, 12, tzinfo=tz), lat, lon)
        gh = (pos["Jupiter"] - bride[1]) % 12 + 1
        if gh in GURU_AVOID:
            skipped["guru"] += 1
            d += timedelta(days=1)
            continue
        sh = (pos["Sun"] - groom[1]) % 12 + 1
        wins = []
        ts = None if strict_tara else set(range(1, 10))      # default: Tara is shown, Chandra bala is required (Varaha)
        wb = personal_windows(c, d, tz_name, bride[0], bride[1], lang, cfg["nak"], c["rahu_kala"], "vivaha", lat, lon, None, cfg, ts)
        wg = personal_windows(c, d, tz_name, groom[0], groom[1], lang, cfg["nak"], c["rahu_kala"], "vivaha", lat, lon, None, cfg, ts)
        for a in wb:
            for b in wg:
                s = max(datetime.fromisoformat(a["start_iso"]), datetime.fromisoformat(b["start_iso"]))
                e = min(datetime.fromisoformat(a["end_iso"]), datetime.fromisoformat(b["end_iso"]))
                if (e - s).total_seconds() >= 15 * 60:
                    wins.append({"start": s.strftime("%H:%M"), "end": e.strftime("%H:%M"),
                                 "bride": {"tara": a["tara"], "tara_ok": a["tara_no"] in TARA_OK, "chandra_house": a["chandra_house"]},
                                 "groom": {"tara": b["tara"], "tara_ok": b["tara_no"] in TARA_OK, "chandra_house": b["chandra_house"]},
                                 "start_iso": s.isoformat(), "end_iso": e.isoformat()})
        if wins and cfg["lagna"]:     # keep only the hours when the rising sign and the houses are shuddha (Ontikoppal lagna set)
            allowed_l = set(cfg["lagna"]) | set(cfg.get("lagna_mid", ()))
            cut = []
            for w in wins:
                s0 = datetime.fromisoformat(w["start_iso"])
                e0 = datetime.fromisoformat(w["end_iso"])
                for s1, e1, lag, sc in shuddhi.lagna_windows("vivaha", [(s0, e0)], lat, lon, allowed_l, set()):
                    cut.append({**w, "start": s1.strftime("%H:%M"), "end": e1.strftime("%H:%M"),
                                "lagna": N.pick(N.RASI_EN, N.RASI_KN, lag, lang), "grade": sc[0]})
            wins = cut
        if not wins:
            skipped["hours"] += 1
            d += timedelta(days=1)
            continue
        wins.sort(key=lambda w: w["start"])
        card = day_card(d, lat, lon, tz_name, lang, system)
        card["asta"] = ast
        card["rahu_kala"] = c["rahu_kala"]
        card["abhijit"] = c["abhijit_muhurta"]
        card["pair"] = {"windows": wins,
                        "guru": {"house": gh, "level": "best" if gh in GURU_BEST else "puja"},
                        "surya": {"house": sh, "good": sh in SURYA_GOOD},
                        "grade": "A" if gh in GURU_BEST and sh in SURYA_GOOD else "B"}
        out.append(card)
        d += timedelta(days=1)
    return {"event": cfg["label"][1 if kn else 0], "days": out, "skipped": skipped, "pair": True,
            "disclaimer": "For a couple: days come from the Ontikoppal marriage table (month, star, tithi, weekday, no Guru/Shukra asta). "
                          "Guru bala is read for the bride and days with Jupiter in the 4th, 8th or 12th from her rasi are left out. "
                          "Surya bala is shown for the groom. Chandra bala must hold for both in the hours listed, and Tara bala is shown for each" + (" and also required" if strict_tara else "") + ". "
                          "Lagna shuddhi and family custom must be confirmed with a qualified purohit."}


def muhurta_days(event: str, start: date, end: date, lat, lon, tz_name, lang="en", system="ontikoppal", person=None, lagna=False):
    """person = (janma nakshatra 0..26, janma rasi 0..11) personalises namakarana / griha pravesha."""
    cfg = EVENTS[event]
    if person is not None and event not in PERSONAL:
        person = None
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
        if person is not None and event == "namakarana":   # Sankranti day is avoided for naming (Drik Panchang)
            sk = sankranti_info(d, lat, lon, tz_name, system)
            if sk and not sk[2]:
                d += timedelta(days=1)
                continue
        if person is not None:   # personalised: month and weekday must fit; tithi and star are checked hour by hour
            gate = ok_masa and ok_vara and not blocked      # tithi and star are checked hour by hour
        else:
            gate = score >= 3 and ok_masa and not blocked
        if gate:
            card = day_card(d, lat, lon, tz_name, lang, system)
            card["asta"] = ast
            card["match"] = {"month": ok_masa, "nakshatra": ok_nak, "tithi": ok_tithi, "weekday": ok_vara,
                             "score": score, "of": 4}
            card["rahu_kala"] = c["rahu_kala"]
            card["abhijit"] = c["abhijit_muhurta"]
            if person is None and lagna and cfg.get("lagna"):
                lwn = general_windows(c, d, tz_name, event, lat, lon, cfg, lang)
                if not lwn:
                    d += timedelta(days=1)
                    continue
                card["lagna_windows"] = lwn
            if person is not None:
                w = personal_windows(c, d, tz_name, person[0], person[1], lang, cfg["nak"], c["rahu_kala"], event, lat, lon,
                                     person[2] if len(person) > 2 else None, cfg)
                if not w:
                    d += timedelta(days=1)
                    continue
                card["personal"] = {"windows": w, "grade": min(x["grade"] for x in w)}
            results.append(card)
        d += timedelta(days=1)
    return {"event": cfg["label"][1 if lang == "kn" else 0], "days": results,
            "disclaimer": "Indicative only: checks month, nakshatra, tithi and weekday, and skips Guru/Shukra asta for marriage, "
                          "upanayana and house works. Lagna shuddhi, "
                          "personal tara/chandra bala and local custom must be confirmed "
                          "with a qualified purohit." if person is None else
                          "Personalised: hours are kept only when Tara and Chandra Bala fit the janma star and rasi, the star is allowed, "
                          "yoga and karana are clean, Rahu Kala, Yamaganda, Varjyam and eclipse/sutak are out, and lagna and house shuddhi hold (grade A also has no kartari, no Moon with a graha, no Mars in the 8th; grade B has one of these). Durmuhurta and Bhrigu-shatka are not checked. "
                          "Rules follow the Ontikoppal book tables; other traditions differ.",
            "personalised": person is not None}
