"""FastAPI service: panchang, calendar/festivals, muhurta, birth chart, kundali milan."""
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Optional
from zoneinfo import ZoneInfo

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import astro as A
import dashaphala
import dashareading
import yogas
import bhavesha
import groupstudy
import phalaconj
import gulika
import svstate
import svdasha
import lifeareas
import phases
import grahabhava
import phalayoga
import records
import conjunct, trigraha, dashabhukti, nabhasa, chaturgraha, bhavabala, avphala, bjyoga, karmajiva, bjdvigraha, bjnakshatra, bjmoonrasi, bjgraharasi, bjmisc, jaimini, jaipada, jaichara, phalaraja, phalabhukti, svraja, svmisc, svkarma, svdvi, svninth, svhouse, svbhukti, svlagna, remedies, janmadosha
import rajayoga
import reminders
import sankalpa
import shraddha
import ssmodel
import ashtaka, bala, lalita, cal, chart, gunagrid, match, matchreport, panchang, ref, report
import names as N
from cities import CITIES

app = FastAPI(title="Jyotish API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


def place(city: Optional[str], lat: Optional[float], lon: Optional[float], tz: Optional[str]):
    if lat is not None and lon is not None:
        tzn = tz or "Asia/Kolkata"
    else:
        c = CITIES.get(city or "Bengaluru")
        if not c:
            raise HTTPException(404, f"Unknown city {city}")
        lat, lon, tzn = c
    try:
        ZoneInfo(tzn)
    except Exception:
        raise HTTPException(400, f"Bad timezone {tzn}")
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise HTTPException(400, "lat/lon out of range")
    return lat, lon, tzn


def lang_of(lang: str):
    if lang not in ("en", "kn"):
        raise HTTPException(400, "lang must be en or kn")
    return lang


@app.get("/api/health")
def health():
    return {"ok": True}


@app.get("/api/cities")
def cities():
    return [{"name": k, "lat": v[0], "lon": v[1], "tz": v[2]} for k, v in CITIES.items()]


@app.get("/api/geocode")
def geocode(q: str = Query(..., min_length=2, max_length=80), lang: str = "en"):
    """Server-side place search (India) so the app works even if the browser blocks the direct call."""
    import json
    import urllib.parse
    import urllib.request
    url = ("https://geocoding-api.open-meteo.com/v1/search?count=10&format=json&countryCode=IN&language="
           + ("kn" if lang == "kn" else "en") + "&name=" + urllib.parse.quote(q))
    try:
        with urllib.request.urlopen(url, timeout=8) as f:
            return json.load(f)
    except Exception as e:  # noqa: BLE001
        raise HTTPException(502, f"geocoder unavailable: {e}")


def _sys(s: str, *days) -> str:
    """Ontikoppal (Surya Siddhanta) is fitted to the 2025-26 book, so it is only used for dates near that period;
    everywhere else the true (Drik) positions are used, which agree with other apps."""
    if s == "modern" or (days and not ssmodel.covers(*days)):
        return "modern"
    return "ontikoppal"


@app.get("/api/panchang")
def get_panchang(date_: Optional[date] = Query(None, alias="date"), city: Optional[str] = None,
                 lat: Optional[float] = None, lon: Optional[float] = None, tz: Optional[str] = None,
                 lang: str = "en", sunrise_centre: bool = False, system: str = "ontikoppal"):
    la, lo, tzn = place(city, lat, lon, tz)
    d = date_ or datetime.now(ZoneInfo(tzn)).date()
    sy = _sys(system, d)
    out = panchang.compute(d, la, lo, tzn, lang_of(lang), center_disc=sunrise_centre, system=sy)
    out["system_requested"] = _sys(system)
    return out


@app.get("/api/calendar")
def get_calendar(year: int = Query(..., ge=1900, le=2100), month: int = Query(..., ge=1, le=12),
                 city: Optional[str] = None, lat: Optional[float] = None, lon: Optional[float] = None,
                 tz: Optional[str] = None, lang: str = "en", system: str = "ontikoppal"):
    la, lo, tzn = place(city, lat, lon, tz)
    return {"year": year, "month": month, "days": cal.month_calendar(year, month, la, lo, tzn, lang_of(lang), _sys(system, date(year, month, 1), (date(year, month, 28) + timedelta(days=8)).replace(day=1) - timedelta(days=1)))}


@app.get("/api/info")
def get_info(lang: str = "en"):
    d = ref.info(lang_of(lang))
    d["gochara"] = ref.gochara_table(lang_of(lang))
    d["events"] = list(cal.EVENTS)
    d["vakra"] = ref.vakra_table(lang_of(lang))
    d["vastu"] = ref.vastu(lang_of(lang))
    d["gowli"] = ref.gowli(lang_of(lang))
    d["rasi_lucky"] = [ref.rasi_lucky(i, lang_of(lang)) for i in range(12)]
    return d


@app.get("/api/sankalpa")
def get_sankalpa(date_: Optional[date] = Query(None, alias="date"), time: Optional[str] = None,
                 city: Optional[str] = None, lat: Optional[float] = None, lon: Optional[float] = None,
                 tz: Optional[str] = None, lang: str = "kn", system: str = "ontikoppal", place_name: str = "",
                 gotra: str = "", name: str = "", purpose: str = "general", custom: str = ""):
    la, lo, tzn = place(city, lat, lon, tz)
    z = ZoneInfo(tzn)
    now = datetime.now(z)
    d = date_ or now.date()
    try:
        hh, mm = ([int(x) for x in time.split(":")[:2]] if time else ([now.hour, now.minute] if d == now.date() else [8, 0]))
        dt = datetime(d.year, d.month, d.day, hh, mm, tzinfo=z)
    except Exception:
        raise HTTPException(400, "time must be HH:MM")
    if purpose not in sankalpa.PURPOSE:
        raise HTTPException(400, f"purpose must be one of {list(sankalpa.PURPOSE)}")
    out = sankalpa.build(dt, la, lo, tzn, lang_of(lang), _sys(system, d), place_name or (city or ""), gotra, name, purpose, custom)
    out["system_requested"] = _sys(system)
    out["system_used"] = _sys(system, d)
    out["purposes"] = list(sankalpa.PURPOSE)
    return out


@app.get("/api/shraddha")
def get_shraddha(death_date: date, death_time: str = "12:00", city: Optional[str] = None, lat: Optional[float] = None,
                 lon: Optional[float] = None, tz: Optional[str] = None, lang: str = "en", system: str = "ontikoppal",
                 rule: str = "chandra", years: int = Query(8, ge=1, le=15)):
    if rule not in ("chandra", "saura"):
        raise HTTPException(400, "rule must be chandra or saura")
    la, lo, tzn = place(city, lat, lon, tz)
    try:
        hh, mm = [int(x) for x in death_time.split(":")[:2]]
        dt = datetime(death_date.year, death_date.month, death_date.day, hh, mm, tzinfo=ZoneInfo(tzn))
    except Exception:
        raise HTTPException(400, "death_time must be HH:MM")
    return shraddha.find(dt, la, lo, tzn, years, rule, _sys(system, death_date), lang_of(lang),
                         sy_for=lambda d: _sys(system, d))


from fastapi.responses import Response


@app.get("/api/reminders.ics")
def get_reminders(city: Optional[str] = None, lat: Optional[float] = None, lon: Optional[float] = None,
                  tz: Optional[str] = None, lang: str = "kn", system: str = "ontikoppal",
                  start: Optional[date] = None, days: int = Query(30, ge=1, le=120)):
    la, lo, tzn = place(city, lat, lon, tz)
    s = start or datetime.now(ZoneInfo(tzn)).date()
    body = reminders.build(s, days, la, lo, tzn, lang_of(lang), lambda d: _sys(system, d), city or "")
    return Response(body, media_type="text/calendar; charset=utf-8",
                    headers={"Content-Disposition": 'attachment; filename="panchanga.ics"'})


@app.get("/api/muhurta")
def get_muhurta(event: str, start: date, end: date, city: Optional[str] = None,
                lat: Optional[float] = None, lon: Optional[float] = None, tz: Optional[str] = None,
                lang: str = "en", system: str = "ontikoppal",
                nak: Optional[int] = Query(None, ge=1, le=27), pada: Optional[int] = Query(None, ge=1, le=4),
                jl: Optional[int] = Query(None, ge=1, le=12),
                nak2: Optional[int] = Query(None, ge=1, le=27), pada2: Optional[int] = Query(None, ge=1, le=4),
                strict: int = 0, lagna: int = 0):
    if event not in cal.EVENTS:
        raise HTTPException(400, f"event must be one of {list(cal.EVENTS)}")
    if end < start or (end - start).days > (400 if nak is not None else 180):
        raise HTTPException(400, "range must be 0-180 days (0-400 when a birth star is given)")
    la, lo, tzn = place(city, lat, lon, tz)
    person = None
    if event == "vivaha" and nak is not None and nak2 is not None:      # bride (nak) and groom (nak2)
        rb, rg = cal.rasi_of(nak - 1, pada), cal.rasi_of(nak2 - 1, pada2)
        if rb is None or rg is None:
            raise HTTPException(400, "pada is needed for a star that spans two rasis")
        return cal.vivaha_pair(start, end, la, lo, tzn, lang_of(lang), _sys(system, start, end), (nak - 1, rb), (nak2 - 1, rg), bool(strict))
    if nak is not None:
        r = cal.rasi_of(nak - 1, pada)
        if r is None:
            raise HTTPException(400, "pada is needed for this nakshatra (it spans two rasis)")
        person = (nak - 1, r, None if jl is None else jl - 1)
    return cal.muhurta_days(event, start, end, la, lo, tzn, lang_of(lang), _sys(system, start, end), person, bool(lagna))


class Birth(BaseModel):
    place: Optional[str] = None
    date: date
    time: str  # HH:MM (24h, local)
    city: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    tz: Optional[str] = None


def birth_dt(b: Birth):
    la, lo, tzn = place(b.city, b.lat, b.lon, b.tz)
    try:
        hh, mm = [int(x) for x in b.time.split(":")[:2]]
        dt = datetime(b.date.year, b.date.month, b.date.day, hh, mm, tzinfo=ZoneInfo(tzn))
    except Exception:
        raise HTTPException(400, "time must be HH:MM")
    return dt, la, lo


class StarReq(Birth):
    lang: str = "en"
    system: str = "ontikoppal"


@app.post("/api/birthstar")
def post_birthstar(r: StarReq):
    """Janma nakshatra, pada and rasi from date, time and place of birth (same Moon as the birth chart)."""
    dt, la, lo = birth_dt(r)
    sy = _sys(r.system, r.date)
    jd = A.to_jd(dt)
    ml = ssmodel.moon_lon(jd) if sy == "ontikoppal" else A.moon_lon(jd)
    n, pada = A.nakshatra_of(ml)
    lg = lang_of(r.lang)
    d11 = r.date + timedelta(days=10)   # birth day counted as day 1
    return {"nakshatra_no": n + 1, "nakshatra": N.pick(N.NAK_EN, N.NAK_KN, n, lg), "pada": pada,
            "rasi_no": A.rasi_of(ml) + 1, "lagna_no": A.rasi_of(A.ascendant(jd, la, lo)) + 1, "rasi": N.pick(N.RASI_EN, N.RASI_KN, A.rasi_of(ml), lg),
            "day11": d11.isoformat(), "day12": (d11 + timedelta(days=1)).isoformat(), "system": sy}


class ChartReq(Birth):
    lang: str = "en"
    system: str = "ontikoppal"


@app.post("/api/chart")
def post_chart(r: ChartReq):
    dt, la, lo = birth_dt(r)
    sy = _sys(r.system, r.date)
    sysreq = _sys(r.system)
    c = chart.birth_chart(dt, la, lo, lang_of(r.lang), sy)
    c["system"] = sy
    c["system_requested"] = sysreq
    c["report"] = report.build(dt, c, lang_of(r.lang), system=sy)
    c["report"]["navamsa_lagna"] = N.pick(N.RASI_EN, N.RASI_KN, chart.navamsa_rasi(A.ascendant(A.to_jd(dt), la, lo)), lang_of(r.lang))
    lons, lag = c["_lons"], c["_lagna"]
    c["yogini"] = chart.yogini(lons["Moon"], dt, lang_of(r.lang))
    c["ashtakavarga"] = ashtaka.compute(lons, lag)
    retro = {p["key"]: p["retrograde"] for p in c["planets"]}
    c["shadbala"] = bala.compute(dt, la, lo, dt.tzinfo.key, lons, lag, retro)
    c["dasha_phala"] = dashaphala.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["dasha_phala"]["lords"] = dashareading.lords(lons, lag, lang_of(r.lang))
    for _p, _v in c["dasha_phala"]["lords"].items():
        for _tone, _t in svstate.entries(_p, lons, lang_of(r.lang)) + svdasha.entries(_p, lons, lag, lang_of(r.lang)):
            _v["reasons"].insert(max(len(_v["reasons"]) - 1, 0), {"s": "+" if _tone == "good" else "-", "t": _t})
    c["dasha_phala"]["pairs"] = dashareading.pairs(lons, lag, lang_of(r.lang), dashareading.pair_results(lons, lag, retro, lang_of(r.lang)))
    for _md, _row in c["dasha_phala"]["pairs"].items():
        for _ad, _v in _row.items():
            try:
                _x = svbhukti.rel(_md, _ad, lons, lang_of(r.lang))
            except Exception:
                _x = None
            if _x:
                _v["book"] = {"tone": _x[0], "text": _x[1]}
                _parts = _v["note"].split(" | ")
                _parts.insert(max(len(_parts) - 1, 0), _x[1])
                _v["note"] = " | ".join(_parts)
    c["dasha_phala"]["jp"] = dashabhukti.compute(lang_of(r.lang))
    c["dasha_phala"]["pd"] = phalabhukti.compute(lang_of(r.lang))
    c["remedies"] = remedies.table(lang_of(r.lang))
    c["janmadosha"] = janmadosha.compute(lons, lang_of(r.lang))
    c["dasha_reading"] = dashareading.compute(lons, lag, c["dasha_phala"]["lords"], lang_of(r.lang), retro)
    c["dasha_periods"] = dashareading.periods(lons, lag, c["dasha_phala"]["lords"], lang_of(r.lang), retro)
    c["yogas"] = yogas.compute(lons, lag, lang_of(r.lang)) + phalayoga.compute(lons, lag, lang_of(r.lang))
    c["yogas"] += rajayoga.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += nabhasa.compute(lons, lag, lang_of(r.lang))
    c["bhavabala"] = bhavabala.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["bhavesha"] = bhavesha.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    _en = c["bhavesha"] if lang_of(r.lang) != "kn" else bhavesha.compute(lons, lag, c["shadbala"]["rows"], "en")
    c["life_areas"] = lifeareas.compute(c, lang_of(r.lang), _en)
    c["purushartha"] = lifeareas.purushartha(c, lang_of(r.lang))
    _ist = ZoneInfo("Asia/Kolkata")
    c["phases"] = phases.compute(c["moon"]["rasi_no"], datetime.now(_ist), _ist, lang_of(r.lang))
    c["grahabhava"] = grahabhava.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["conjunctions"] = conjunct.compute(lons, lag, lang_of(r.lang)) + trigraha.compute(lons, lag, lang_of(r.lang)) + chaturgraha.compute(lons, lag, lang_of(r.lang))
    c["gochara"] = ref.transits(A.rasi_of(lons["Moon"]), lag, datetime.now(dt.tzinfo), sy, lang_of(r.lang))
    c["yogas"] += bjyoga.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["conjunctions"] += bjdvigraha.compute(lons, lag, lang_of(r.lang))
    c["conjunctions"] += phalaconj.compute(lons, lag, lang_of(r.lang))
    try:
        c["gulika"] = gulika.compute(dt, la, lo, lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    except Exception:
        c["gulika"] = None
    c["group_study"] = groupstudy.compute(lons, lag, c["bhavesha"], c["grahabhava"], c["conjunctions"], lang_of(r.lang))
    c["bj_nakshatra"] = bjnakshatra.compute(lons, lang_of(r.lang))
    c["bj_nakshatra"]["rasi"] = bjmoonrasi.compute(lons, lang_of(r.lang))
    c["bj_nakshatra"]["lagna"] = bjmoonrasi.compute(lons, lang_of(r.lang), sign=lag)
    c["bj_rasi"] = bjgraharasi.compute(lons, lang_of(r.lang))
    c["bj_jup"] = bjmisc.jupiter_house(lons, lag, lang_of(r.lang))
    c["yogas"] += bjmisc.compute(lons, lag, lang_of(r.lang))
    c["yogas"] += svmisc.compute(lons, lag, c["lagna"]["degree_in_sign"], c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += svkarma.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += svdvi.compute(lons, lag, lang_of(r.lang))
    c["yogas"] += svninth.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += svhouse.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += svlagna.compute(lons, lag, lang_of(r.lang))
    c["yogas"] += svraja.compute(lons, lag, c["lagna"]["degree_in_sign"], c["shadbala"]["rows"], lang_of(r.lang))
    c["yogas"] += phalaraja.compute(lons, lag, retro, c["shadbala"]["rows"], lang_of(r.lang))
    c["karmajiva"] = karmajiva.compute(lons, lag, c["shadbala"]["rows"], lang_of(r.lang))
    c["jaimini"] = jaimini.compute(lons, lag, lang_of(r.lang))
    c["jaimini"]["yogas"] = jaimini.karaka_yogas(lons, lag, lang_of(r.lang))
    c["jaimini"]["arudha"] = jaipada.compute(lons, lag, lang_of(r.lang))
    c["chara"] = jaichara.compute(lons, lag, dt.replace(tzinfo=None), lang_of(r.lang), datetime.now(ZoneInfo(dt.tzinfo.key)).replace(tzinfo=None))
    c["av_phala"] = {"natal": avphala.natal(lons, lag, c["ashtakavarga"]["bav"], c["shadbala"]["rows"], lang_of(r.lang)),
                     "transit": avphala.transit(c["ashtakavarga"]["bav"], lag, c["gochara"]["rows"], lang_of(r.lang))}
    c["lucky"] = ref.rasi_lucky(A.rasi_of(lons["Moon"]), lang_of(r.lang))
    c.pop("_lons"), c.pop("_lagna")
    return c


class Person(BaseModel):
    name: Optional[str] = None
    # either janma nakshatra (1-27) + pada (1-4) ...
    nakshatra: Optional[int] = None
    pada: Optional[int] = None
    # ... or full birth details
    birth: Optional[Birth] = None


class MatchReq(BaseModel):
    bride: Person
    groom: Person
    lang: str = "en"
    system: str = "ontikoppal"


def person_moon(p: Person, system: str = "ontikoppal"):
    """Return (moon_lon, manglik_or_None)."""
    if p.birth:
        dt, la, lo = birth_dt(p.birth)
        c = chart.birth_chart(dt, la, lo, "en", _sys(system, p.birth.date))
        return c["moon"]["longitude"], c["manglik"]
    if p.nakshatra and p.pada and 1 <= p.nakshatra <= 27 and 1 <= p.pada <= 4:
        return match.moon_from_nakshatra(p.nakshatra, p.pada), None
    raise HTTPException(400, "Give nakshatra (1-27) and pada (1-4), or full birth details")


@app.post("/api/match")
def post_match(r: MatchReq):
    lang_of(r.lang)
    bm, bmang = person_moon(r.bride, _sys(r.system))
    gm, gmang = person_moon(r.groom, _sys(r.system))
    out = {"ashtakoota": match.ashtakoota(bm, gm), "dashakoota": match.dashakoota(bm, gm),
           "book_guna": gunagrid.lookup(bm, gm, lang_of(r.lang)),
           "lalita": lalita.book(bm, gm, lang_of(r.lang)),
           "same_star": [dict(x, text=("ಒಂಟಿಕೊಪ್ಪಲ್: " if lang_of(r.lang) == "kn" else "Ontikoppal: ") + x["text"]) for x in ref.same_star_rules(bm, gm, lang_of(r.lang))] + lalita.star_rules(bm, gm, lang_of(r.lang))}
    kn = lang_of(r.lang) == "kn"
    mline = None
    if bmang is not None and gmang is not None:
        bal = bmang["net_present"] == gmang["net_present"]
        yn = (lambda v: "ಇದೆ" if v else "ಇಲ್ಲ") if kn else (lambda v: "present" if v else "absent")
        mline = (f"ಕುಜ ದೋಷ: ವಧುವಿಗೆ {yn(bmang['net_present'])}, ವರನಿಗೆ {yn(gmang['net_present'])}: " + ("ಸಮತೋಲನ." if bal else "ಅಸಮತೋಲನ; ಪುರೋಹಿತರಿಂದ ಪರಿಹಾರ ವಿಚಾರಿಸಿ.")) if kn else \
                f"Kuja dosha: bride {yn(bmang['net_present'])}, groom {yn(gmang['net_present'])}: " + ("balanced." if bal else "not balanced; ask a purohit about remedies.")
        out["manglik"] = {
            "bride": bmang, "groom": gmang, "balanced": bal,
            "note": ("ಕುಜ ದೋಷವನ್ನು ಲಗ್ನದಿಂದ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ (ಚಂದ್ರ, ಶುಕ್ರನಿಂದಲೂ ತೋರಿಸಲಾಗಿದೆ). ಇಬ್ಬರಿಗೂ ಇದ್ದರೆ ಅಥವಾ ಇಬ್ಬರಿಗೂ ಇಲ್ಲದಿದ್ದರೆ ಸಮತೋಲನ ಎಂದು ಪರಿಗಣಿಸುತ್ತಾರೆ; ಪರಿಹಾರವನ್ನು ಪುರೋಹಿತರಿಂದ ದೃಢಪಡಿಸಿಕೊಳ್ಳಿ."
                     if kn else "Kuja dosha is counted from Lagna (also Moon, Venus shown). Both having it, or neither, "
                     "is traditionally considered balanced; confirm cancellations with a qualified astrologer."),
        }
    else:
        out["manglik"] = None
        out["manglik_note"] = ("ಕುಜ ದೋಷಕ್ಕೆ ಇಬ್ಬರ ಜನ್ಮ ದಿನಾಂಕ, ಸಮಯ, ಸ್ಥಳ ಬೇಕು." if kn else "Manglik needs full birth details (date, time, place) for both.")
    out["fallback"] = any(p.birth and _sys(r.system, p.birth.date) != _sys(r.system) for p in (r.bride, r.groom))
    out["full"] = matchreport.build(bm, gm, lang_of(r.lang), mline, out["lalita"])
    f = out["full"]
    # birth details block (only for people given with full birth data)
    def binfo(p):
        if not p.birth:
            return None
        dt, la, lo = birth_dt(p.birth)
        sy = _sys(r.system, p.birth.date)
        c = chart.birth_chart(dt, la, lo, lang_of(r.lang), sy)
        lg = c["lagna"]
        return {"date": p.birth.date.strftime("%d-%m-%Y"), "time": p.birth.time, "place": p.birth.place or p.birth.city or f"{la:.3f}, {lo:.3f}",
                "lagna": f"{lg['rasi']} {lg['degree_in_sign']:.1f}°", "method": sy}
    out["births"] = {"bride": binfo(r.bride), "groom": binfo(r.groom)}
    bgk = out["book_guna"]
    tot = f["total"]
    bsc = out["lalita"]["total"]
    unbal = out.get("manglik") is not None and not out["manglik"]["balanced"]
    problems = []
    if f["crit"]: problems.append("ರಜ್ಜು/ವೇಧ" if kn else "Rajju/Vedha")
    if f["unresolved"]: problems.append(", ".join(f["unresolved"]))
    if unbal: problems.append("ಕುಜ ದೋಷ ಅಸಮತೋಲನ" if kn else "Kuja dosha not balanced")
    low = bsc < 18
    consult = bool(problems) or low
    if kn:
        bk = "ಕನಿಷ್ಠ ಮಿತಿ" if bsc == 18 else ("ಮಿತಿಗಿಂತ ಹೆಚ್ಚು" if bsc > 18 else "ಮಿತಿಗಿಂತ ಕಡಿಮೆ")
        t = (f"ಗುಣ {bsc}/36 ({bk}); ದ್ವಾದಶಕೂಟ {f['matched12']}/12. ")
        t += ("ಗಮನಿಸಬೇಕಾದದ್ದು: " + "; ".join(problems) + ". " if problems else "ರಜ್ಜು, ವೇಧ, ನಾಡಿ, ಭಕೂಟ ಮತ್ತು ಕುಜ ದೋಷದಲ್ಲಿ ಪರಿಹಾರವಾಗದ ದೋಷ ಕಂಡುಬಂದಿಲ್ಲ. ")
        t += "ಗುಣ ಸಂಖ್ಯೆಗಿಂತ ರಜ್ಜು, ವೇಧ, ನಾಡಿ, ಕುಜ ದೋಷ ಹೆಚ್ಚು ಮುಖ್ಯ."
        head = "ಪುರೋಹಿತರ ಸಲಹೆ ಪಡೆಯಿರಿ" if consult else ("ಶುಭ ಹೊಂದಾಣಿಕೆ" if bsc >= 25 else "ಒಪ್ಪಬಹುದಾದ (ಮಧ್ಯಮ) ಹೊಂದಾಣಿಕೆ")
    else:
        bk = "at the minimum" if bsc == 18 else ("above the minimum" if bsc > 18 else "below the minimum")
        t = f"Guna {bsc}/36 ({bk}); Dwadasha koota {f['matched12']}/12. "
        t += ("Points to note: " + "; ".join(problems) + ". " if problems else "No uncancelled dosha in Rajju, Vedha, Nadi, Bhakoot or Kuja. ")
        t += "Rajju, Vedha, Nadi and Kuja matter more than the total."
        head = "Consult a purohit" if consult else ("A favourable match" if bsc >= 25 else "An acceptable (moderate) match")
    out["verdict"] = {"head": head, "text": t, "consult": consult}
    # make the book (panchanga table) score the headline of the overall summary
    hard = bool(f["crit"] or f["unresolved"] or bsc < 18)
    if hard:
        grade = "bad"
    elif consult:
        grade = "mid"
    else:
        grade = "good" if bsc >= 25 else "mid"
    if kn:
        gtxt = {"bad": "ಈ ಜೋಡಿಗೆ ಶಿಫಾರಸು ಇಲ್ಲ; ಪುರೋಹಿತರ ಸಲಹೆ ಅಗತ್ಯ.", "mid": "ಮಧ್ಯಮ ಹೊಂದಾಣಿಕೆ: ಕೆಳಗಿನ ಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.", "good": "ಹೊಂದಾಣಿಕೆ ಶುಭ."}[grade]
        l0 = f"ಗುಣ (ಘಟಿತಾರ್ಥ ರತ್ನಾಕರ): {bsc} / 36 ({bk}). ಕನಿಷ್ಠ 18 ಗುಣ ಬೇಕು."
    else:
        gtxt = {"bad": "Not recommended as it stands; consult a purohit.", "mid": "A moderate match: review the points below.", "good": "A favourable match."}[grade]
        l0 = f"Guna (Ghatitartha Ratnakara): {bsc} / 36 ({bk}). A minimum of 18 is needed."
    f["summary"]["lines"] = [l0] + f["summary"]["lines"][1:]
    f["summary"]["grade"], f["summary"]["text"] = grade, gtxt
    out["bride_name"], out["groom_name"] = r.bride.name or "", r.groom.name or ""
    out["disclaimer"] = ("ಗುಣಮೇಲನ ಒಂದು ಸಾಂಪ್ರದಾಯಿಕ ಮಾರ್ಗದರ್ಶನ; ಅಂತಿಮ ತೀರ್ಮಾನವಲ್ಲ. ಅರ್ಹ ಜ್ಯೋತಿಷಿ/ಪುರೋಹಿತರೊಂದಿಗೆ ದೃಢಪಡಿಸಿಕೊಳ್ಳಿ."
                         if kn else "Matching is a traditional aid, not a verdict on a relationship. Confirm with a qualified astrologer/purohit.")
    return out


from fastapi.responses import FileResponse

HERE = Path(__file__).resolve().parent
app.include_router(records.router)
_PUBLIC = {"sw.js": "application/javascript", "manifest.webmanifest": "application/manifest+json",
           "icon-192.png": "image/png", "icon-512.png": "image/png", "icon-maskable-512.png": "image/png"}
_FONTS = {"serif-kn.woff2": "font/woff2"}


@app.get("/")
@app.get("/index.html")
def _index():
    return FileResponse(HERE / "index.html", media_type="text/html")


@app.get("/.well-known/assetlinks.json")
def _assetlinks():
    return FileResponse(HERE / "assetlinks.json", media_type="application/json")


@app.get("/fonts/{name}")
def _font(name: str):
    if name in _FONTS:
        return FileResponse(HERE / "fonts" / name, media_type=_FONTS[name], headers={"Cache-Control": "public, max-age=31536000"})
    raise HTTPException(404, "Not found")


@app.get("/{name}")
def _public(name: str):
    if name in _PUBLIC:
        return FileResponse(HERE / name, media_type=_PUBLIC[name])
    raise HTTPException(404, "Not found")
