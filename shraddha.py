"""Annual (abdika) shraddha dates from the death date.

Rule used: the death's lunar month (amanta), paksha and tithi are repeated every year; the shraddha is held on the
day the tithi prevails in aparahna (the 4th of the 5 equal parts of the daytime). If it prevails in aparahna on both
days the day with the larger overlap is taken; kshaya cases (no overlap) are flagged. Adhika months are skipped.
The solar (Souramana) option repeats the solar month and tithi."""
from datetime import date, datetime, timedelta

import panchang as P
import names as N


def _spans(d):
    """[(start, end, number)] of the tithis touching this panchanga day (first start is open)."""
    out, prev = [], None
    for t in d["tithi"]:
        out.append((prev, datetime.fromisoformat(t["end_iso"]), t["number"]))
        prev = datetime.fromisoformat(t["end_iso"])
    return out


def _window(d, day):
    tz = datetime.fromisoformat(d["tithi"][0]["end_iso"]).tzinfo
    sr = datetime.fromisoformat(f"{day.isoformat()}T{d['sunrise']}:00").replace(tzinfo=tz)
    ss = datetime.fromisoformat(f"{day.isoformat()}T{d['sunset']}:00").replace(tzinfo=tz)
    part = (ss - sr) / 5
    return sr + part * 3, sr + part * 4, sr, ss


def _overlap(spans, a, b, number):
    tot = 0.0
    for s, e, n in spans:
        if n != number:
            continue
        s = s or a - timedelta(days=2)
        lo, hi = max(a, s), min(b, e)
        if hi > lo:
            tot += (hi - lo).total_seconds()
    return tot / 60


def death_details(dt: datetime, lat, lon, tz_name, system):
    day = dt.date()
    d = P.compute(day, lat, lon, tz_name, "en", system=system)
    sr = datetime.fromisoformat(f"{day.isoformat()}T{d['sunrise']}:00").replace(tzinfo=dt.tzinfo)
    if dt < sr:
        day -= timedelta(days=1)
        d = P.compute(day, lat, lon, tz_name, "en", system=system)
    t = next((x for x in d["tithi"] if datetime.fromisoformat(x["end_iso"]) > dt), d["tithi"][-1])
    return day, d, t["number"]


def _masa_at(d, tn):
    """Lunar month of the moment the tithi tn prevails: a day that begins on amavasya but has shukla
    tithis later belongs to the next month for those tithis."""
    m = d["masa"]
    if tn <= 15 and d["tithi"][0]["number"] > 15:
        m = N.MASA_EN[(N.MASA_EN.index(m) + 1) % 12]
    return m


def _match(d, masa, sun_rasi, rule, tn=None):
    if rule == "chandra":
        if tn is None:
            return d["masa"] == masa and not d["adhika_masa"]
        nxt = _masa_at(d, tn) != d["masa"]
        return _masa_at(d, tn) == masa and (not d["adhika_masa"] or nxt)
    return d["sun_rasi"] == sun_rasi


def _nm(d, tn):
    return next((x["name"] for x in d["tithi"] if x["number"] == tn), d["tithi"][0]["name"])


def find(dt: datetime, lat, lon, tz_name, years=8, rule="chandra", system="ontikoppal", lang="en", sy_for=None):
    dday, dd, tn = death_details(dt, lat, lon, tz_name, system)
    masa, sun_rasi = dd["masa"], dd["sun_rasi"]
    out = []
    for y in range(1, years + 1):
        try:
            centre = dday.replace(year=dday.year + y)
        except ValueError:
            centre = dday.replace(year=dday.year + y, day=28)
        sysn = sy_for(centre) if sy_for else system
        cache = {}

        def get(day):
            if day not in cache:
                cache[day] = P.compute(day, lat, lon, tz_name, "en", system=sysn)
            return cache[day]
        hit = None  # coarse pass: find a day inside the right month
        for off in range(-20, 52, 5):
            day = centre + timedelta(days=off)
            if _match(get(day), masa, sun_rasi, rule):
                hit = (day, get(day)["tithi"][0]["number"])
                break
        if hit is None:
            continue
        best, flag = None, None
        c, tc = hit
        for delta in ((tn - tc) % 30, (tn - tc) % 30 - 30):
            for k in range(-3, 4):
                day = c + timedelta(days=delta + k)
                d = get(day)
                if not _match(d, masa, sun_rasi, rule, tn):
                    continue
                a, b, sr, ss = _window(d, day)
                ov = _overlap(_spans(d), a, b, tn)
                if ov > 0 and (best is None or ov > best[0] + 1e-6):
                    best = (ov, day)
        if best is None:
            flag = "kshaya"
            for delta in ((tn - tc) % 30, (tn - tc) % 30 - 30):
                for k in range(-3, 4):
                    day = c + timedelta(days=delta + k)
                    d = get(day)
                    if not _match(d, masa, sun_rasi, rule):
                        continue
                    a, b, sr, ss = _window(d, day)
                    ov = _overlap(_spans(d), sr, ss, tn)
                    if ov > 0 and (best is None or day < best[1]):   # Dharma Sindhu: touches aparahna on neither day -> the first day
                        best = (ov, day)
        if best is None:
            continue
        ov, day = best
        both, alt = False, None
        if flag is None:
            for off in (-1, 1):
                nd = day + timedelta(days=off)
                d = get(nd)
                a, b, _, _ = _window(d, nd)
                if _match(d, masa, sun_rasi, rule, tn) and _overlap(_spans(d), a, b, tn) > 0:
                    both, alt = True, nd.isoformat()
        d2 = P.compute(day, lat, lon, tz_name, lang, system=sysn)
        out.append({"year": day.year, "date": day.isoformat(), "weekday": d2["vara"]["name"],
                    "tithi": _nm(d2, tn), "masa": d2["masa"], "note": "kshaya" if flag else ("both" if both else None), "alt": alt})
    tl = P.compute(dday, lat, lon, tz_name, lang, system=system)
    return {"death": {"date": dday.isoformat(), "masa": tl["masa"], "tithi_number": tn,
                      "paksha": ("ಕೃಷ್ಣ" if lang == "kn" else "Krishna") if tn > 15 else ("ಶುಕ್ಲ" if lang == "kn" else "Shukla"),
                      "tithi_name": _nm(tl, tn), "rule": rule}, "dates": out}
