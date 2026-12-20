"""Final-stage muhurta checks for personalised results: eclipses with sutak, and lagna / house shuddhi
sampled through the day. Rules follow the Ontikoppal book tables in ref.py (lagna sets, ashtama / dvadasha shuddhi)
plus the commonly stated malefic-in-lagna and malefic-aspect rules (Drik Panchang for Namakarana)."""
from datetime import datetime, timedelta, timezone
from functools import lru_cache

import swisseph as swe

import astro as A

BODIES = [("Sun", swe.SUN), ("Moon", swe.MOON), ("Mars", swe.MARS), ("Mercury", swe.MERCURY),
          ("Jupiter", swe.JUPITER), ("Venus", swe.VENUS), ("Saturn", swe.SATURN)]
MALEFIC = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}
SOLAR_SUTAK_H, LUNAR_SUTAK_H = 12, 9


def _utc(jd):
    y, m, d, h = swe.revjul(jd)
    return datetime(y, m, d, tzinfo=timezone.utc) + timedelta(hours=h)


@lru_cache(maxsize=64)
def eclipse_spans(year: int, lat: float, lon: float):
    """(start, end) UTC spans, sutak included, of eclipses visible from the place within +-1 month of the year's span."""
    geo = (lon, lat, 0)
    jd = swe.julday(year, 1, 1, 0) - 30
    stop = swe.julday(year + 1, 1, 1, 0) + 30
    out = []
    for fn in ("sol", "lun"):
        t = jd
        for _ in range(8):
            r = (swe.sol_eclipse_when_loc if fn == "sol" else swe.lun_eclipse_when_loc)(t, geo, swe.FLG_SWIEPH)
            tr = r[1]
            if tr[0] > stop:
                break
            if fn == "sol":
                a, b = tr[1] or tr[0] - 0.04, tr[4] or tr[0] + 0.04
                h = SOLAR_SUTAK_H
            else:
                g = swe.lun_eclipse_when(tr[0] - 2, swe.FLG_SWIEPH, 0)
                h = LUNAR_SUTAK_H
                # umbral (total / partial) eclipses only; penumbral ones carry no restriction
                a, b = (g[1][2], g[1][3]) if g[0] & (4 | 16) else (0, 0)
            if a and b:
                out.append((_utc(a) - timedelta(hours=h), _utc(b)))
            t = tr[0] + 20
    return tuple(out)


def sky(dt, lat, lon):
    jd = A.to_jd(dt)
    pos = {n: A.rasi_of(A.lon_speed(b, jd)[0]) for n, b in BODIES}
    r = A.rahu_lon(jd)
    pos["Rahu"], pos["Ketu"] = A.rasi_of(r), A.rasi_of(r + 180)
    return pos, A.rasi_of(A.ascendant(jd, lat, lon))


def lagna_ok(event, lag, pos, allowed, bad_lagnas):
    """True if the rising sign and the houses from it pass the shuddhi rules for the event."""
    if lag not in allowed or lag in bad_lagnas:
        return False
    house = {p: (r - lag) % 12 + 1 for p, r in pos.items()}
    occ = lambda h: [p for p, x in house.items() if x == h]
    if event == "namakarana":                       # ashtama shuddhi + lagna free of malefics and their aspect
        if occ(8):
            return False
        if any(p in MALEFIC for p in occ(1)):
            return False
        if any(p in MALEFIC for p in occ(7)):
            return False
        if house["Mars"] in (4, 8) or house["Saturn"] in (3, 10):
            return False
    elif event == "griha_pravesha":                 # dvadasha shuddhi + 8th house free of malefics
        if occ(12) or any(p in MALEFIC for p in occ(8)):
            return False
    return True


def lagna_windows(event, spans, lat, lon, allowed, bad_lagnas, step=5, min_min=15):
    """Cut each (start, end) span down to the minutes when lagna and house shuddhi hold."""
    out = []
    for s, e in spans:
        t, cur = s, None
        while t < e:
            pos, lag = sky(t, lat, lon)
            ok = lagna_ok(event, lag, pos, allowed, bad_lagnas)
            if ok and cur is None:
                cur = [t, lag]
            if not ok and cur is not None:
                out.append((cur[0], t, cur[1]))
                cur = None
            t += timedelta(minutes=step)
        if cur is not None:
            out.append((cur[0], e, cur[1]))
    return [(a, b, l) for a, b, l in out if (b - a).total_seconds() >= min_min * 60]
