"""Detailed Jataka report built on top of chart.birth_chart output."""
from datetime import datetime
from zoneinfo import ZoneInfo

import astro as A
import ssmodel as SS
import chart as C
import match as M
import names as N

RASI_LORD = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars",
             "Jupiter", "Saturn", "Saturn", "Jupiter"]
EXALT = {"Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5, "Jupiter": 3, "Venus": 11, "Saturn": 6}
OWN = {"Sun": [4], "Moon": [3], "Mars": [0, 7], "Mercury": [2, 5], "Jupiter": [8, 11],
       "Venus": [1, 6], "Saturn": [9, 10]}
COMBUST = {"Moon": 12, "Mars": 17, "Mercury": 14, "Jupiter": 11, "Venus": 10, "Saturn": 15}
# traditional starting syllables for the four padas of each nakshatra
SYLLABLES_KN = [
    "ಚು ಚೆ ಚೊ ಲ", "ಲಿ ಲು ಲೆ ಲೊ", "ಅ ಇ ಉ ಎ", "ಒ ವ ವಿ ವು", "ವೆ ವೊ ಕ ಕಿ", "ಕು ಘ ಙ ಛ", "ಕೆ ಕೊ ಹ ಹಿ", "ಹು ಹೆ ಹೊ ಡ",
    "ಡಿ ಡು ಡೆ ಡೊ", "ಮ ಮಿ ಮು ಮೆ", "ಮೊ ಟ ಟಿ ಟು", "ಟೆ ಟೊ ಪ ಪಿ", "ಪು ಷ ಣ ಠ", "ಪೆ ಪೊ ರ ರಿ", "ರು ರೆ ರೊ ತ", "ತಿ ತು ತೆ ತೊ",
    "ನ ನಿ ನು ನೆ", "ನೊ ಯ ಯಿ ಯು", "ಯೆ ಯೊ ಬ ಬಿ", "ಬು ಧ ಭ ಢ", "ಬೆ ಬೊ ಜ ಜಿ", "ಖಿ ಖು ಖೆ ಖೊ", "ಗ ಗಿ ಗು ಗೆ", "ಗೊ ಸ ಸಿ ಸು",
    "ಸೆ ಸೊ ದ ದಿ", "ದು ಥ ಝ ಞ", "ದೆ ದೊ ಚ ಚಿ"]

SYLLABLES = [
    "Chu Che Cho La", "Li Lu Le Lo", "A I U E", "O Va Vi Vu", "Ve Vo Ka Ki", "Ku Gha Nga Chha",
    "Ke Ko Ha Hi", "Hu He Ho Da", "Di Du De Do", "Ma Mi Mu Me", "Mo Ta Ti Tu", "Te To Pa Pi",
    "Pu Sha Na Tha", "Pe Po Ra Ri", "Ru Re Ro Ta", "Ti Tu Te To", "Na Ni Nu Ne", "No Ya Yi Yu",
    "Ye Yo Bha Bhi", "Bhu Dha Pha Dha", "Bhe Bho Ja Ji", "Khi Khu Khe Kho", "Ga Gi Gu Ge",
    "Go Sa Si Su", "Se So Da Di", "Du Tha Jha Na", "De Do Cha Chi"]
NADI = ["Adi", "Madhya", "Antya"]
NAKSHATRA_LORD = [C.DASHA_ORDER[i % 9][0] for i in range(27)]


def _pl(name, lang):
    return name if lang == "en" else N.PLANET_KN[N.PLANET_EN.index(name)]


def _dms(x):
    d = int(x)
    m = int((x - d) * 60)
    s = int(round(((x - d) * 60 - m) * 60))
    if s == 60:
        s, m = 0, m + 1
    if m == 60:
        m, d = 0, d + 1
    return f"{d}°{m:02d}′{s:02d}″"


def _dignity(name, rasi):
    if name in EXALT:
        if rasi == EXALT[name]:
            return "exalted"
        if rasi == (EXALT[name] + 6) % 12:
            return "debilitated"
        if rasi in OWN[name]:
            return "own"
    return ""


def build(dt: datetime, c: dict, lang: str, now: datetime | None = None, system: str = "ontikoppal"):
    lons, lagna = c["_lons"], c["_lagna"]
    jd = A.to_jd(dt)
    pl = lambda n: _pl(n, lang)  # noqa: E731
    rn = lambda i: N.pick(N.RASI_EN, N.RASI_KN, i, lang)  # noqa: E731
    nn = lambda i: N.pick(N.NAK_EN, N.NAK_KN, i, lang)  # noqa: E731

    # ---- panchang at birth
    f_el, f_yoga = (SS.elongation, SS.yoga_angle) if system == "ontikoppal" else (A.elongation, A.yoga_angle)
    el = f_el(jd)
    t_no = int(el // 12) + 1
    yg = int(f_yoga(jd) // (360 / 27))
    k_idx = int(el // 6)
    mn, mp = A.nakshatra_of(lons["Moon"])
    sn, sp = A.nakshatra_of(lons["Sun"])
    moon_rasi = A.rasi_of(lons["Moon"])
    birth = {
        "weekday": N.pick(N.VARA_EN, N.VARA_KN, (dt.weekday() + 1) % 7, lang),
        "tithi": N.tithi_name(t_no, lang),
        "paksha": N.PAKSHA[lang][0 if t_no <= 15 else 1],
        "nakshatra": nn(mn), "pada": mp,
        "yoga": N.pick(N.YOGA_EN, N.YOGA_KN, yg, lang),
        "karana": N.karana_name(k_idx, lang),
    }

    # ---- avakahada (janma details from the Moon)
    moon_info = {
        "janma_rasi": rn(moon_rasi), "janma_rasi_lord": pl(RASI_LORD[moon_rasi]),
        "janma_nakshatra": nn(mn), "pada": mp, "nakshatra_lord": pl(NAKSHATRA_LORD[mn]),
        "sun_sign": rn(A.rasi_of(lons["Sun"])),
        "sun_nakshatra": f"{nn(sn)}-{sp}",
        "name_syllable": (SYLLABLES_KN if lang == "kn" else SYLLABLES)[mn].split()[mp - 1],
        "gana": M.GANA_NAME[M.NAK_GANA[mn]],
        "yoni": M.YONI_ANIMALS[M.NAK_YONI[mn]],
        "nadi": NADI[[0, 1, 2, 2, 1, 0][mn % 6]],
        "varna": M.VARNA_NAME[M.VARNA[moon_rasi]],
        "vashya": M.VASHYA_NAME[M.vashya_group(lons["Moon"])],
        "rajju": M.RAJJU_NAME[M.NAK_RAJJU[mn]],
        "lagna_lord": pl(RASI_LORD[lagna]),
    }

    # ---- planets (detailed)
    rows = []
    for name in ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]:
        l = lons[name]
        rs = A.rasi_of(l)
        n, p = A.nakshatra_of(l)
        retro = next(r["retrograde"] for r in c["planets"] if r["key"] == name)
        status = []
        d = _dignity(name, rs)
        if d:
            status.append(d)
        if retro:
            status.append("retro")
        if name in COMBUST:
            sep = abs((l - lons["Sun"] + 180) % 360 - 180)
            lim = COMBUST[name] - (2 if retro and name in ("Mercury", "Venus") else 0)
            if sep < lim:
                status.append("combust")
        rows.append({
            "planet": pl(name), "key": name, "rasi": rn(rs), "rasi_no": rs + 1,
            "dms": _dms(l % 30), "house": (rs - lagna) % 12 + 1,
            "nakshatra": nn(n), "pada": p, "nak_lord": pl(NAKSHATRA_LORD[n]),
            "rasi_lord": pl(RASI_LORD[rs]), "navamsa": rn(C.navamsa_rasi(l)),
            "navamsa_no": C.navamsa_rasi(l) + 1, "status": status,
        })

    # ---- houses (bhava) with whole-sign lords
    houses = []
    for h in range(1, 13):
        rs = (lagna + h - 1) % 12
        lord = RASI_LORD[rs]
        lord_house = (A.rasi_of(lons[lord]) - lagna) % 12 + 1
        houses.append({
            "house": h, "rasi": rn(rs), "lord": pl(lord), "lord_in": lord_house,
            "planets": [r["planet"] for r in rows if r["house"] == h],
        })

    # ---- navamsa chart
    nav = {}
    for r in rows:
        nav.setdefault(r["navamsa_no"], []).append(r["planet"])

    # ---- dasha: current MD/AD as of now
    now = now or datetime.now(ZoneInfo("UTC"))
    nd = now.date().isoformat()
    cur = None
    for m in c["dasha"]["mahadasha"]:
        if m["start"] <= nd < m["end"]:
            ad = next((a for a in m["antardasha"] if a["start"] <= nd < a["end"]), None)
            pd_ = next((x for x in ad["pratyantar"] if x["start"] <= nd < x["end"]), None) if ad else None
            cur = {"mahadasha": m["lord"], "md_start": m["start"], "md_end": m["end"],
                   "antardasha": ad["lord"] if ad else None,
                   "ad_start": ad["start"] if ad else None, "ad_end": ad["end"] if ad else None,
                   "pratyantar": pd_["lord"] if pd_ else None,
                   "pd_start": pd_["start"] if pd_ else None, "pd_end": pd_["end"] if pd_ else None}
            break

    # ---- Sade Sati / Ashtama Shani (Saturn from natal Moon, as of now)
    sat_now = A.lon(A.SATURN, A.to_jd(now))
    d_sat = (A.rasi_of(sat_now) - moon_rasi) % 12 + 1
    phase = {12: "Sade Sati – rising phase (12th from Moon)", 1: "Sade Sati – peak phase (over Moon)",
             2: "Sade Sati – setting phase (2nd from Moon)", 8: "Ashtama Shani (8th from Moon)",
             4: "Ardhashtama Shani (4th from Moon)"}.get(d_sat)
    sade = {"saturn_now_in": rn(A.rasi_of(sat_now)), "from_moon": d_sat,
            "status": phase or "None at present"}

    return {"birth_panchang": birth, "janma": moon_info, "planets": rows, "houses": houses,
            "navamsa_chart": [{"rasi_no": k, "rasi": rn(k - 1), "planets": v} for k, v in sorted(nav.items())],
            "current_dasha": cur, "sade_sati": sade}
