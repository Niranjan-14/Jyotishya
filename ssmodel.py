"""Surya Siddhanta (traditional, as used by Ontikoppal/Mysuru panchangas) Sun and Moon longitudes.

Mean motions come from the Surya Siddhanta revolution counts. The Moon's mandochcha phase, epicycle and a few small
offsets were fitted to 58 tithi and nakshatra end times printed in the Ontikoppal 2025-26 panchanga
(Apr 2025 - Mar 2026): rms 3.7 min, worst 10 min. Yoga and karana come from the same model and are not yet checked
against the book."""
import math
from datetime import date

COVER_START, COVER_END = date(2024, 4, 1), date(2027, 3, 31)   # fitted to Apr 2025 - Mar 2026; drift stays about 1 deg within a year either side


def covers(*days) -> bool:
    return all(COVER_START <= d <= COVER_END for d in days)

D_MAHAYUGA = 1577917828.0
REV_SUN, REV_MOON, REV_MOON_APO = 4320000, 57753336, 488203
KALI_JD = 588465.5          # Kali epoch (midnight, Ujjain)
UJJAIN = 75.7633
SUN_APO = 77 + 17 / 60
# fitted to the Ontikoppal book
MOON_APO_OFF, MOON_MEAN_OFF, MOON_EPI, MOON_EPI_VAR, SUN_OFF = 269.68614, 0.12186, 32.26083, 1.16964, 0.01031


def _ahar(jd_ut: float) -> float:
    return jd_ut + UJJAIN / 360.0 - KALI_JD


def _mean(rev: float, a: float) -> float:
    return 360.0 * ((rev * a / D_MAHAYUGA) % 1.0)


def moon_lon(jd: float) -> float:
    a = _ahar(jd)
    m = _mean(REV_MOON, a) + MOON_MEAN_OFF
    ma = math.radians(m - (_mean(REV_MOON_APO, a) + MOON_APO_OFF))
    r = MOON_EPI - MOON_EPI_VAR * abs(math.sin(ma))
    return (m + math.degrees(math.asin(r / 360 * math.sin(ma)))) % 360


def sun_lon(jd: float) -> float:
    a = _ahar(jd)
    m = _mean(REV_SUN, a) + SUN_OFF
    ma = math.radians(m - SUN_APO)
    r = 14.0 - (20 / 60) * abs(math.sin(ma))
    return (m - math.degrees(math.asin(r / 360 * math.sin(ma)))) % 360


def elongation(jd: float) -> float:
    return (moon_lon(jd) - sun_lon(jd)) % 360


def yoga_angle(jd: float) -> float:
    return (moon_lon(jd) + sun_lon(jd)) % 360
