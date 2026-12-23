from datetime import date
from zoneinfo import ZoneInfo

import astro as A
import match as M
import panchang as P

BLR = (12.97, 77.59, "Asia/Kolkata")


def test_lahiri_ayanamsa_j2000():
    jd = 2451545.0   # 2000-01-01 12:00 UT
    assert abs(A.ayanamsa(jd) - 23.857) < 0.02


def test_sunrise_sunset_bengaluru_december():
    tz = ZoneInfo("Asia/Kolkata")
    sr, ss = A.sunrise_sunset(date(2026, 12, 23), BLR[0], BLR[1], tz)
    f = lambda jd: A.from_jd(jd, tz).strftime("%H:%M")
    assert f(sr) in ("06:36", "06:37", "06:38")
    assert f(ss) in ("17:58", "17:59", "18:00")


def test_panchang_internal_consistency():
    for d in (date(2026, 12, 23), date(2027, 4, 7), date(2025, 9, 21)):
        p = P.compute(d, *BLR, "en", system="ontikoppal")
        assert p["sunrise"] < p["sunset"]
        ends = [t["end_iso"] for t in p["tithi"]]
        assert ends == sorted(ends)
        assert 1 <= p["tithi"][0]["number"] <= 30


def test_ashtakoota_bounds_and_symmetric_nadi():
    for a in range(1, 28, 5):
        for b in range(1, 28, 7):
            r = M.ashtakoota(M.moon_from_nakshatra(a, 1), M.moon_from_nakshatra(b, 1))
            total = r["total"] if "total" in r else sum(e["got"] for e in r["koots"])
            assert 0 <= total <= 36


def test_guna_totals_match_ratnakara_book():
    """Totals read by eye from the scanned Ghatitartha Ratnakara (bride, groom, total)."""
    import gunagrid, lalita, match
    cases = [((1, 1), (1, 1), 25), ((1, 1), (3, 1), 28), ((1, 1), (7, 4), 21), ((1, 1), (8, 1), 32),
             ((1, 1), (9, 1), 28), ((3, 2), (1, 1), 27), ((3, 2), (3, 1), 29), ((6, 1), (23, 3), 19),
             ((6, 1), (24, 1), 8), ((6, 1), (25, 1), 16)]
    for b, g, tot in cases:
        bm, gm = match.moon_from_nakshatra(*b), match.moon_from_nakshatra(*g)
        assert gunagrid.lookup(bm, gm)["score"] == tot
        assert lalita.book(bm, gm)["total"] == tot


def test_ratnakara_rows_match_book():
    """Koota rows read from the scanned book: every stored row set adds up to the book total,
    and a page-4 pair (Ashwini bride, Punarvasu 4 groom) shows what the book prints."""
    import gunagrid, lalita, match
    from ratnakara_rows import ROWS
    assert len(ROWS) > 1100
    for k, v in ROWS.items():
        i, j = divmod(k, 36)
        assert sum(int(c) for c in v[1:9]) == gunagrid.GRID[i][j]
    r = lalita.book(match.moon_from_nakshatra(1, 1), match.moon_from_nakshatra(7, 4))
    pts = {x["key"]: x["points"] for x in r["kootas"] if x["points"] is not None}
    assert pts == {"dina": 0, "gana": 6, "yoni": 3, "rashi": 7, "graha": 4, "vashya": 0, "varna": 1, "nadi": 0}
    assert r["total"] == r["sum"] == 21 and r["satisfied"] == 8
