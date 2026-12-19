"""Core astronomy helpers on top of Swiss Ephemeris (Moshier, no data files needed).

Defaults follow drik-ganita with Lahiri (Chitrapaksha) ayanamsa, the convention used by
most Karnataka panchangas and by Drik Panchang.
"""
import math
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import swisseph as swe

def _sid():
    """Swiss Ephemeris keeps the sidereal mode per thread; web workers run in a thread pool, so every
    sidereal calculation must (re)assert Lahiri itself instead of relying on import-time state."""
    swe.set_sid_mode(swe.SIDM_LAHIRI, 0, 0)


_sid()
FLAGS = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED

SUN, MOON, MARS, MERCURY, JUPITER, VENUS, SATURN = (
    swe.SUN, swe.MOON, swe.MARS, swe.MERCURY, swe.JUPITER, swe.VENUS, swe.SATURN)


def to_jd(dt: datetime) -> float:
    u = dt.astimezone(timezone.utc)
    return swe.julday(u.year, u.month, u.day, u.hour + u.minute / 60 + u.second / 3600 + u.microsecond / 3.6e9)


def from_jd(jd: float, tz: ZoneInfo) -> datetime:
    y, m, d, h = swe.revjul(jd)
    base = datetime(y, m, d, tzinfo=timezone.utc) + timedelta(hours=h)
    return base.astimezone(tz)


def lon(body: int, jd: float) -> float:
    _sid()
    return swe.calc_ut(jd, body, FLAGS)[0][0] % 360


def lon_speed(body: int, jd: float):
    _sid()
    xx = swe.calc_ut(jd, body, FLAGS)[0]
    return xx[0] % 360, xx[3]


def rahu_lon(jd: float) -> float:
    _sid()
    return swe.calc_ut(jd, swe.TRUE_NODE, FLAGS)[0][0] % 360


def ayanamsa(jd: float) -> float:
    _sid()
    return swe.get_ayanamsa_ut(jd)


def elongation(jd: float) -> float:
    return (lon(MOON, jd) - lon(SUN, jd)) % 360


def yoga_angle(jd: float) -> float:
    return (lon(MOON, jd) + lon(SUN, jd)) % 360


def moon_lon(jd: float) -> float:
    return lon(MOON, jd)


def segment_end(f, seg: float, jd: float, limit: float = 3.0, step: float = 0.02) -> float:
    """First instant after jd at which floor(f/seg) changes."""
    idx0 = int(f(jd) // seg)
    t = jd
    while t < jd + limit:
        t2 = t + step
        if int(f(t2) // seg) != idx0:
            lo, hi = t, t2
            for _ in range(45):
                mid = (lo + hi) / 2
                if int(f(mid) // seg) == idx0:
                    lo = mid
                else:
                    hi = mid
            return hi
        t = t2
    return jd + limit


def segment_start(f, seg: float, jd: float, limit: float = 3.0, step: float = 0.02) -> float:
    """Last instant before jd at which floor(f/seg) changed."""
    idx0 = int(f(jd) // seg)
    t = jd
    while t > jd - limit:
        t2 = t - step
        if int(f(t2) // seg) != idx0:
            lo, hi = t2, t
            for _ in range(45):
                mid = (lo + hi) / 2
                if int(f(mid) // seg) == idx0:
                    hi = mid
                else:
                    lo = mid
            return lo
        t = t2
    return jd - limit


def new_moon_near(jd: float, el=None) -> float:
    """Root of elongation == 0 closest to jd (searching +-3 days)."""
    el = el or elongation

    def g(t):
        return ((el(t) + 180) % 360) - 180
    lo, hi = jd - 3.0, jd + 3.0
    # step to bracket the upward zero-crossing
    t = lo
    prev = g(t)
    while t < hi:
        t += 0.1
        cur = g(t)
        if prev < 0 <= cur and abs(cur - prev) < 90:
            a, b = t - 0.1, t
            for _ in range(45):
                m = (a + b) / 2
                if g(m) < 0:
                    a = m
                else:
                    b = m
            return b
        prev = cur
    return jd


def sunrise_no_refraction(date_local, lat: float, lon_: float, tz: ZoneInfo, alt: float = 0.0) -> float:
    """Upper-limb sunrise without refraction. Kannada drik panchangas (checked against the Mysuru
    Panchanga Mandira book) count ghati-vighati from this instant, ~2.3 min after the refracted sunrise."""
    start = datetime(date_local.year, date_local.month, date_local.day, tzinfo=tz)
    return swe.rise_trans(to_jd(start), swe.SUN, swe.CALC_RISE | swe.BIT_NO_REFRACTION, (lon_, lat, alt),
                          1013.25, 15.0, swe.FLG_MOSEPH)[1][0]


def sunrise_sunset(date_local, lat: float, lon_: float, tz: ZoneInfo, alt: float = 0.0,
                   center_disc: bool = False):
    """Sunrise/sunset for the civil date (aware datetimes in tz). Upper limb + refraction by default,
    as Drik Panchang does."""
    start = datetime(date_local.year, date_local.month, date_local.day, tzinfo=tz)
    jd0 = to_jd(start)
    extra = swe.BIT_DISC_CENTER if center_disc else 0
    geo = (lon_, lat, alt)
    r = swe.rise_trans(jd0, swe.SUN, swe.CALC_RISE | extra, geo, 1013.25, 15.0, swe.FLG_MOSEPH)[1][0]
    s = swe.rise_trans(r, swe.SUN, swe.CALC_SET | extra, geo, 1013.25, 15.0, swe.FLG_MOSEPH)[1][0]
    return r, s


def moonrise_moonset(date_local, lat, lon_, tz, alt=0.0):
    start = datetime(date_local.year, date_local.month, date_local.day, tzinfo=tz)
    jd0 = to_jd(start)
    geo = (lon_, lat, alt)
    out = {}
    for key, flag in (("rise", swe.CALC_RISE), ("set", swe.CALC_SET)):
        try:
            t = swe.rise_trans(jd0, swe.MOON, flag, geo, 1013.25, 15.0, swe.FLG_MOSEPH)[1][0]
            out[key] = t
        except Exception:
            out[key] = None
    return out


def rasi_of(lon_deg: float) -> int:
    return int(lon_deg // 30) % 12


def nakshatra_of(lon_deg: float):
    seg = 360 / 27
    n = int(lon_deg // seg)
    pada = int((lon_deg % seg) // (seg / 4)) + 1
    return n, pada


def ascendant(jd: float, lat: float, lon_: float) -> float:
    _sid()
    cusps, ascmc = swe.houses_ex(jd, lat, lon_, b"W", swe.FLG_SIDEREAL)
    return ascmc[0] % 360
