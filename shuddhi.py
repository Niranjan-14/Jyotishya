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
    """None if the rising sign / houses fail the core shuddhi rules, else (grade, score): grade 'A' = every check passes,
    'B' = core rules pass but a milder maha-dosha (kartari, Moon with a graha, kujashtama) is present;
    score = benefics (Jupiter, Venus, Mercury, Moon) in kendra / trikona."""
    if lag not in allowed or lag in bad_lagnas:
        return None
    house = {p: (r - lag) % 12 + 1 for p, r in pos.items()}
    occ = lambda h: [p for p, x in house.items() if x == h]
    mal = lambda h: any(p in MALEFIC for p in occ(h))
    # maha-doshas with a plain definition (ekavimsati maha-dosha list)
    if mal(1) or mal(7):                                  # udayasta shuddhi: no malefic in lagna or 7th
        return None
    if house["Moon"] in (6, 8, 12):                       # shashtashta-riphagata Chandra
        return None
    minor = (mal(12) and mal(2)                           # kartari: malefics on both sides of the lagna
             or any(p != "Moon" and pos[p] == pos["Moon"] for p in pos)   # sagraha Chandra: Moon with another graha
             or house["Mars"] == 8)                       # kujashtama
    if event == "namakarana":                             # ashtama shuddhi + malefic aspect on lagna
        if occ(8) or house["Mars"] == 4 or house["Saturn"] in (3, 10):
            return None
    elif event == "griha_pravesha":                       # dvadasha shuddhi + 8th free of malefics
        if occ(12) or mal(8):
            return None
    elif event == "prayana":                              # Ontikoppal: ashtama shuddhi; Muhurta Chintamani (yatra lagna): Moon not in 1/6/8/12, Saturn not in 10, Venus not in 7
        if occ(8) or house["Moon"] == 1 or house["Saturn"] == 10 or house["Venus"] == 7:
            return None
    return ("B" if minor else "A"), sum(1 for p in ("Jupiter", "Venus", "Mercury", "Moon") if house[p] in (1, 4, 5, 7, 9, 10))


def lagna_windows(event, spans, lat, lon, allowed, bad_lagnas, step=5, min_min=15):
    """Cut each (start, end) span down to the minutes when lagna and house shuddhi hold; returns (start, end, lagna, score)."""
    out = []
    for s, e in spans:
        t, cur = s, None
        while t < e:
            pos, lag = sky(t, lat, lon)
            sc = lagna_ok(event, lag, pos, allowed, bad_lagnas)
            if sc is not None and (cur is None or cur[1] != lag or cur[2][0] != sc[0]):
                if cur is not None:
                    out.append((cur[0], t, cur[1], cur[2]))
                cur = [t, lag, sc]
            elif sc is None and cur is not None:
                out.append((cur[0], t, cur[1], cur[2]))
                cur = None
            t += timedelta(minutes=step)
        if cur is not None:
            out.append((cur[0], e, cur[1], cur[2]))
    return [w for w in out if (w[1] - w[0]).total_seconds() >= min_min * 60]
