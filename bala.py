"""Shadbala (six-fold planetary strength) for the seven planets, in virupas (60 virupa = 1 rupa).
Built from the classical (Parashari) definitions; see README for the conventions used."""
import math
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import swisseph as swe

import astro as A

PL = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
LORD = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"]
# deep exaltation longitudes (sidereal, degrees from Aries)
EXALT_DEG = {"Sun": 10, "Moon": 33, "Mars": 298, "Mercury": 165, "Jupiter": 95, "Venus": 357, "Saturn": 200}
MOOLA = {"Sun": (4, 0, 20), "Moon": (1, 3, 30), "Mars": (0, 0, 12), "Mercury": (5, 15, 20),
         "Jupiter": (8, 0, 10), "Venus": (6, 0, 15), "Saturn": (10, 0, 20)}
OWN = {"Sun": [4], "Moon": [3], "Mars": [0, 7], "Mercury": [2, 5], "Jupiter": [8, 11], "Venus": [1, 6], "Saturn": [9, 10]}
NAT = {  # natural relationship: friends, enemies (everything else neutral)
    "Sun": ({"Moon", "Mars", "Jupiter"}, {"Venus", "Saturn"}),
    "Moon": ({"Sun", "Mercury"}, set()),
    "Mars": ({"Sun", "Moon", "Jupiter"}, {"Mercury"}),
    "Mercury": ({"Sun", "Venus"}, {"Moon"}),
    "Jupiter": ({"Sun", "Moon", "Mars"}, {"Mercury", "Venus"}),
    "Venus": ({"Mercury", "Saturn"}, {"Sun", "Moon"}),
    "Saturn": ({"Mercury", "Venus"}, {"Sun", "Moon", "Mars"}),
}
NAISARGIKA = {"Sun": 60.0, "Moon": 51.43, "Venus": 42.86, "Jupiter": 34.29, "Mercury": 25.71, "Mars": 17.14, "Saturn": 8.57}
REQUIRED = {"Sun": 390, "Moon": 360, "Mars": 300, "Mercury": 420, "Jupiter": 390, "Venus": 330, "Saturn": 300}
WEEKDAY_LORD = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]  # Sunday = 0
HORA_SEQ = ["Sun", "Venus", "Mercury", "Moon", "Saturn", "Jupiter", "Mars"]
BENEFIC = {"Jupiter", "Venus", "Mercury", "Moon"}
MEAN_L = {  # mean heliocentric longitude (deg) at J2000 and rate per Julian century (tropical, of date)
    "Mercury": (252.250906, 149474.0722491), "Venus": (181.979801, 58519.2130302),
    "Mars": (355.433000, 19141.6964471), "Jupiter": (34.351519, 3036.3027748),
    "Saturn": (50.077444, 1223.5110686), "Sun": (280.46645, 36000.76983)}


def _d(a, b):  # smallest angle between longitudes
    x = abs(a - b) % 360
    return 360 - x if x > 180 else x


def _rasi(l):
    return int(l % 360 // 30)


def _vargas(l):
    """Rasi occupied in D1, D2, D3, D7, D9, D12, D30."""
    r, deg = _rasi(l), l % 30
    odd = r % 2 == 0  # Aries is odd
    d1 = r
    d2 = (4 if deg < 15 else 3) if odd else (3 if deg < 15 else 4)
    d3 = (r + 4 * int(deg // 10)) % 12
    d7 = ((r if odd else (r + 6) % 12) + int(deg // (30 / 7))) % 12
    d9 = int(l * 9 / 30) % 12
    d12 = (r + int(deg // 2.5)) % 12
    if odd:
        d30 = 0 if deg < 5 else 10 if deg < 10 else 8 if deg < 18 else 2 if deg < 25 else 6
    else:
        d30 = 1 if deg < 5 else 5 if deg < 12 else 11 if deg < 20 else 9 if deg < 25 else 7
    return [d1, d2, d3, d7, d9, d12, d30]


def _points(p, rasi, lons, in_d1, deg):
    lord = LORD[rasi]
    if in_d1:
        mr, a, b = MOOLA[p]
        if rasi == mr and a <= deg < b:
            return 45.0
    if rasi in OWN[p]:
        return 30.0
    # compound relationship with the lord of the sign (temporary: lord placed 2,3,4,10,11,12 from planet in D1)
    hp = (_rasi(lons[lord]) - _rasi(lons[p])) % 12 + 1
    tf = hp in (2, 3, 4, 10, 11, 12)
    f, e = NAT[p]
    nat = 1 if lord in f else -1 if lord in e else 0
    s = nat + (1 if tf else -1)
    if nat == 0:
        return 15.0 if tf else 3.75
    return {2: 22.5, 0: 7.5, -2: 1.875}[s]


def compute(dt: datetime, lat: float, lon_: float, tz_name: str, lons: dict, lagna: int, retro: dict):
    tz = ZoneInfo(tz_name)
    jd = A.to_jd(dt)
    L = {p: lons[p] for p in PL}
    rasi = {p: _rasi(L[p]) for p in PL}
    house = {p: (rasi[p] - lagna) % 12 + 1 for p in PL}
    cusps, ascmc = swe.houses_ex(jd, lat, lon_, b"P", swe.FLG_SIDEREAL)
    asc, mc = ascmc[0] % 360, ascmc[1] % 360
    out = {p: {} for p in PL}

    # ---------------- Sthana bala
    for p in PL:
        l = L[p]
        deb = (EXALT_DEG[p] + 180) % 360
        uchcha = _d(l, deb) / 3
        sv = sum(_points(p, v, L, i == 0, l % 30) for i, v in enumerate(_vargas(l)))
        v = _vargas(l)
        odd_r, odd_n = rasi[p] % 2 == 0, v[4] % 2 == 0
        female = p in ("Moon", "Venus")
        oj = (15 if (odd_r != female) else 0) + (15 if (odd_n != female) else 0)
        kendra = 60 if house[p] in (1, 4, 7, 10) else 30 if house[p] in (2, 5, 8, 11) else 15
        dk = int((l % 30) // 10)
        male, neutral = ("Sun", "Mars", "Jupiter"), ("Saturn", "Mercury")
        drek = 15 if (p in male and dk == 0) or (p in neutral and dk == 1) or (female and dk == 2) else 0
        out[p]["uchcha"], out[p]["saptavargaja"], out[p]["ojayugma"] = uchcha, sv, oj
        out[p]["kendradi"], out[p]["drekkana"] = kendra, drek
        out[p]["sthana"] = uchcha + sv + oj + kendra + drek

    # ---------------- Dig bala
    strong = {"Sun": mc, "Mars": mc, "Moon": (mc + 180) % 360, "Venus": (mc + 180) % 360,
              "Mercury": asc, "Jupiter": asc, "Saturn": (asc + 180) % 360}
    for p in PL:
        out[p]["dig"] = _d(L[p], (strong[p] + 180) % 360) / 3

    # ---------------- Kala bala
    day = dt.date()
    sr_jd, ss_jd = A.sunrise_sunset(day, lat, lon_, tz)
    sr, ss = A.from_jd(sr_jd, tz), A.from_jd(ss_jd, tz)
    prev_ss = A.from_jd(A.sunrise_sunset(day - timedelta(days=1), lat, lon_, tz)[1], tz)
    next_sr = A.from_jd(A.sunrise_sunset(day + timedelta(days=1), lat, lon_, tz)[0], tz)
    before_sunrise = dt < sr
    if before_sunrise:
        sr_d = A.from_jd(A.sunrise_sunset(day - timedelta(days=1), lat, lon_, tz)[0], tz)
        ss_d, n_sr = prev_ss, sr
        wd = (dt.date() - timedelta(days=1)).weekday()
    else:
        sr_d, ss_d, n_sr = sr, ss, next_sr
        wd = dt.date().weekday()
    wd = (wd + 1) % 7  # Sunday = 0
    is_day = sr_d <= dt < ss_d
    noon = sr_d + (ss_d - sr_d) / 2
    diff_h = abs((dt - noon).total_seconds()) / 3600 % 24
    nat_ = diff_h if diff_h <= 12 else 24 - diff_h  # hours from local noon, 0 (noon) .. 12 (midnight)
    for p in PL:
        if p == "Mercury":
            nb = 60.0
        elif p in ("Moon", "Mars", "Saturn"):
            nb = 60 * nat_ / 12
        else:
            nb = 60 * (1 - nat_ / 12)
        out[p]["nathonnata"] = nb
    elong = (L["Moon"] - L["Sun"]) % 360
    dd = elong if elong <= 180 else 360 - elong
    for p in PL:
        pb = dd / 3 if p in BENEFIC else 60 - dd / 3
        out[p]["paksha"] = pb * (2 if p == "Moon" else 1)
    # tribhaga
    if is_day:
        third = (ss_d - sr_d) / 3
        k = min(int((dt - sr_d) / third), 2)
        trib = ["Mercury", "Sun", "Saturn"][k]
    else:
        n0, n1 = (ss_d, n_sr)
        third = (n1 - n0) / 3
        k = min(int((dt - n0) / third), 2)
        trib = ["Moon", "Venus", "Mars"][k]
    # abda / masa lords (Raman's ahargana convention)
    def _days_to(year):
        leaps = len([y for y in range(1952, year + 1) if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0])
        return 174 + leaps * 366 + (year - 1951 - leaps) * 365
    ahar = _days_to(dt.year - 1) + dt.timetuple().tm_yday
    order = ["Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun", "Moon"]
    abda = order[(ahar // 360 * 3 + 1) % 7]
    masa = order[(ahar // 30 * 2 + 1) % 7]
    vara = WEEKDAY_LORD[wd]
    hour_idx = int((dt - sr_d).total_seconds() // 3600)
    hora = HORA_SEQ[(HORA_SEQ.index(vara) + hour_idx) % 7]
    # ayana bala via true declination
    dec = {}
    for p in PL:
        body = {"Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS, "Mercury": swe.MERCURY,
                "Jupiter": swe.JUPITER, "Venus": swe.VENUS, "Saturn": swe.SATURN}[p]
        dec[p] = swe.calc_ut(jd, body, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0][1]
    for p in PL:
        d_ = dec[p]
        if p in ("Moon", "Saturn"):
            ay = (23.45 - d_) / 46.9 * 60
        elif p == "Mercury":
            ay = (23.45 + abs(d_)) / 46.9 * 60
        else:
            ay = (23.45 + d_) / 46.9 * 60
        ay = max(0.0, min(60.0, ay))
        out[p]["ayana"] = ay * (2 if p == "Sun" else 1)
    for p in PL:
        o = out[p]
        o["tribhaga"] = 60.0 if (p == trib or p == "Jupiter") else 0.0
        o["abda"] = 15.0 if p == abda else 0.0
        o["masa"] = 30.0 if p == masa else 0.0
        o["vara"] = 45.0 if p == vara else 0.0
        o["hora"] = 60.0 if p == hora else 0.0
        o["yuddha"] = 0.0
    # planetary war (graha yuddha): two of Mars..Saturn within 1 degree of longitude
    DIA = {"Mars": 9.4, "Mercury": 6.6, "Jupiter": 190.4, "Venus": 16.6, "Saturn": 158.0}
    war = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn")]
    lat_ = {p: swe.calc_ut(jd, {"Mars": swe.MARS, "Mercury": swe.MERCURY, "Jupiter": swe.JUPITER,
                                "Venus": swe.VENUS, "Saturn": swe.SATURN}[p], swe.FLG_MOSEPH)[0][1] for p in war}
    for i, p in enumerate(war):
        for q in war[i + 1:]:
            if _d(L[p], L[q]) < 1.0:
                sub = lambda x: sum(out[x][k] for k in ("sthana", "dig", "nathonnata", "paksha", "tribhaga", "hora"))
                amt = abs(sub(p) - sub(q)) / abs(DIA[p] - DIA[q])
                win, lose = (p, q) if lat_[p] > lat_[q] else (q, p)
                out[win]["yuddha"] += amt
                out[lose]["yuddha"] -= amt
    for p in PL:
        o = out[p]
        o["kala"] = sum(o[k] for k in ("nathonnata", "paksha", "tribhaga", "abda", "masa", "vara", "hora", "ayana", "yuddha"))

    # ---------------- Cheshta bala
    T = (jd - 2451545.0) / 36525.0
    ayan = A.ayanamsa(jd)
    mean = {k: (a + b * T - ayan) % 360 for k, (a, b) in MEAN_L.items()}
    sun_mean = mean["Sun"]
    for p in PL:
        if p == "Sun":
            out[p]["cheshta"] = out[p]["ayana"]
        elif p == "Moon":
            out[p]["cheshta"] = out[p]["paksha"] / 2
        else:
            m = mean[p]
            true_l = L[p]
            if p in ("Mercury", "Venus"):
                seeghra, madhya = m, sun_mean
            else:
                seeghra, madhya = sun_mean, m
            ave = (true_l + madhya) / 2 if abs(true_l - madhya) < 180 else ((true_l + madhya + 360) / 2) % 360
            out[p]["cheshta"] = _d(seeghra, ave) / 3

    # ---------------- Naisargika
    for p in PL:
        out[p]["naisargika"] = NAISARGIKA[p]

    # ---------------- Drik bala
    def aspect(src, d):
        # sphuta drishti in virupas of src on a point d degrees ahead of it
        if d < 30:
            v = 0.0
        elif d < 60:
            v = (d - 30) / 2
        elif d < 90:
            v = d - 45
        elif d < 120:
            v = 30 + (120 - d) / 2
        elif d < 150:
            v = 150 - d
        elif d < 180:
            v = (d - 150) * 2
        elif d < 300:
            v = (300 - d) / 2
        else:
            v = 0.0
        if src == "Mars" and (90 <= d < 120 or 210 <= d < 240):
            v = 60.0
        if src == "Jupiter" and (120 <= d < 150 or 240 <= d < 270):
            v = 60.0
        if src == "Saturn" and (60 <= d < 90 or 270 <= d < 300):
            v = 60.0
        return v
    moon_waxing = elong < 180
    for p in PL:
        tot = 0.0
        for q in PL:
            if q == p:
                continue
            a = aspect(q, (L[p] - L[q]) % 360)
            ben = q in ("Jupiter", "Venus", "Mercury") or (q == "Moon" and moon_waxing)
            tot += a if ben else -a
        out[p]["drik"] = tot / 4

    rows = []
    for p in PL:
        o = out[p]
        total = o["sthana"] + o["dig"] + o["kala"] + o["cheshta"] + o["naisargika"] + o["drik"]
        o["total"] = total
        o["rupas"] = total / 60
        o["required"] = REQUIRED[p] / 60
        o["ratio"] = total / REQUIRED[p]
        rows.append({"planet": p, **{k: round(v, 2) for k, v in o.items()}})
    order_ = sorted(range(7), key=lambda i: -rows[i]["ratio"])
    for rk, i in enumerate(order_):
        rows[i]["rank"] = rk + 1
    return {"rows": rows, "lords": {"abda": abda, "masa": masa, "vara": vara, "hora": hora, "tribhaga": trib}}
