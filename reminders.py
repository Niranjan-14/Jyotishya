"""Daily panchanga reminders as an iCalendar (.ics) file the phone's calendar app can import."""
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import cal
import panchang as P


def _fold(line: str) -> str:
    b = line.encode("utf-8")
    if len(b) <= 74:
        return line
    out, cur = [], b""
    for ch in line:
        e = ch.encode("utf-8")
        if len(cur) + len(e) > (74 if not out else 73):
            out.append(cur.decode("utf-8"))
            cur = b""
        cur += e
    out.append(cur.decode("utf-8"))
    return "\r\n ".join(out)


def _esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def build(start: date, days: int, lat, lon, tz_name, lang="kn", system_for=None, place=""):
    kn = lang == "kn"
    tz = ZoneInfo(tz_name)
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Jyotishya//Panchanga//EN", "CALSCALE:GREGORIAN",
         "X-WR-CALNAME:" + _esc("ಪಂಚಾಂಗ" if kn else "Panchanga")]
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for i in range(days):
        d = start + timedelta(days=i)
        sy = system_for(d) if system_for else "ontikoppal"
        c = cal.day_card(d, lat, lon, tz_name, lang, sy)
        p = P.compute(d, lat, lon, tz_name, lang, system=sy)
        tags = ", ".join(t["name"] for t in c["tags"])
        title = f"{c['tithi']} · {c['nakshatra']}" + (f" · {tags}" if tags else "")
        rk = p["rahu_kala"]
        ab = p.get("abhijit_muhurta")
        lines = [f"{c['masa']} {c['paksha']}" + ("" if kn else " paksha"),
                 f"{'ಸೂರ್ಯೋದಯ' if kn else 'Sunrise'} {c['sunrise']}",
                 f"{'ರಾಹುಕಾಲ' if kn else 'Rahu kala'} {rk['start']}–{rk['end']}"]
        if ab:
            lines.append(f"{'ಅಭಿಜಿತ್' if kn else 'Abhijit'} {ab['start']}–{ab['end']}")
        lines.append(f"{'ತಿಥಿ ಮುಗಿಯುವ ಸಮಯ' if kn else 'Tithi ends'} {c['tithi_end']}")
        s = datetime(d.year, d.month, d.day, 6, 0, tzinfo=tz).astimezone(timezone.utc)
        e = s + timedelta(minutes=15)
        L += ["BEGIN:VEVENT", f"UID:{d.isoformat()}-{lat:.2f}-{lon:.2f}@jyotishya", f"DTSTAMP:{stamp}",
              "DTSTART:" + s.strftime("%Y%m%dT%H%M%SZ"), "DTEND:" + e.strftime("%Y%m%dT%H%M%SZ"),
              "SUMMARY:" + _esc(title), "DESCRIPTION:" + _esc("\n".join(lines)),
              "BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:PT0M", "DESCRIPTION:" + _esc(title), "END:VALARM", "END:VEVENT"]
    L.append("END:VCALENDAR")
    return "\r\n".join(_fold(x) for x in L) + "\r\n"
