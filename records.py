"""HTTP side of the private records: what the app sends, the private admin page and the privacy page."""
import csv
import hmac
import html
import io
import os
import re
import time
from datetime import datetime, timezone, timedelta

from fastapi import APIRouter, Cookie, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from pydantic import BaseModel

import store

router = APIRouter()
DEV = re.compile(r"^[A-Za-z0-9_-]{16,64}$")
IST = timezone(timedelta(hours=5, minutes=30))


def _dev(d):
    if not d or not DEV.match(d):
        raise HTTPException(400, "bad device id")
    if store.over_limit(d):
        raise HTTPException(429, "too many")
    return d


class Prof(BaseModel):
    device: str
    date: str
    time: str
    place: str = ""
    lat: float | None = None
    lon: float | None = None
    lang: str = "kn"


class Ev(BaseModel):
    device: str
    kind: str
    name: str = ""


class Fb(BaseModel):
    device: str
    card: str
    verdict: str
    note: str = ""


class Q(BaseModel):
    device: str
    category: str = ""
    text: str
    contact: str = ""
    date: str = ""
    time: str = ""
    place: str = ""
    lang: str = "kn"


@router.post("/api/rec/profile")
def rec_profile(p: Prof):
    store.add_profile(_dev(p.device), p.date, p.time, p.place, p.lat, p.lon, p.lang)
    return {"ok": True}


@router.post("/api/rec/event")
def rec_event(e: Ev):
    store.add_event(_dev(e.device), e.kind, e.name)
    return {"ok": True}


@router.post("/api/rec/feedback")
def rec_fb(f: Fb):
    if f.verdict not in ("yes", "part", "no"):
        raise HTTPException(400, "bad verdict")
    store.add_feedback(_dev(f.device), f.card, f.verdict, f.note)
    return {"ok": True}


@router.post("/api/rec/question")
def rec_q(q: Q):
    if len(q.text.strip()) < 5:
        raise HTTPException(400, "question too short")
    store.add_question(_dev(q.device), q.category, q.text.strip(), q.contact, q.date, q.time, q.place, q.lang)
    return {"ok": True}


@router.get("/api/rec/replies")
def rec_replies(device: str):
    if not DEV.match(device or ""):
        raise HTTPException(400, "bad device id")
    return {"items": store.replies(device)}


# ---------------- private admin ----------------
def _key():
    return os.environ.get("ADMIN_KEY", "")


def _ok(c):
    k = _key()
    return bool(k) and bool(c) and hmac.compare_digest(c.encode(), k.encode())


def _when(ts):
    return datetime.fromtimestamp(ts, IST).strftime("%d %b %H:%M") if ts else ""


E = html.escape
PAGE = """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Admin</title>
<style>body{font:15px system-ui;margin:14px;background:#faf6ee;color:#2a2018}h2{margin:18px 0 6px}table{border-collapse:collapse;width:100%;font-size:13px}
td,th{border-bottom:1px solid #ddd;padding:5px 6px;text-align:left;vertical-align:top}.card{background:#fff;border:1px solid #e6dccb;border-radius:12px;padding:10px;margin:10px 0}
textarea{width:100%;min-height:60px}a{color:#8a4b12}.n{font-size:22px;font-weight:700}</style>"""


@router.get("/admin")
def admin(c: str | None = Cookie(default=None, alias="adm")):
    if not _key():
        return HTMLResponse(PAGE + "<p>Admin is off. Set the ADMIN_KEY environment variable on the server to turn it on.</p>", 503)
    if not _ok(c):
        return HTMLResponse(PAGE + "<h2>Admin</h2><form method=post action=/admin/login><input type=password name=key placeholder=key autofocus> <button>Open</button></form>")
    s = store.stats()
    h = [PAGE, "<h2>Records</h2><div class=card>",
         f"<span class=n>{s['devices']}</span> devices · <span class=n>{s['profiles']}</span> birth details · <span class=n>{s['questions']}</span> questions "
         f"(<b>{s['unanswered']}</b> unanswered) · <span class=n>{s['feedback']}</span> feedback · {s['events']} events"
         + f"<br><small>Stored in: {s['storage']}" + ("" if s['storage'] == 'postgres' else " — temporary on the free plan; set DATABASE_URL to keep records") + "</small>",
         "<p>Download: " + " · ".join(f"<a href='/admin/export.csv?t={t}'>{t}.csv</a>" for t in ("profiles", "questions", "feedback", "events")) + "</p></div>"]
    h.append("<h2>Questions</h2>")
    for q in store.rows("questions", 100):
        h.append(f"<div class=card><b>{E(q['category'] or '')}</b> · {_when(q['ts'])} · {E(q['lang'] or '')}<br>{E(q['text'])}"
                 + (f"<br><small>Born {E(q['bdate'] or '')} {E(q['btime'] or '')} · {E(q['place'] or '')}</small>" if q['bdate'] else "")
                 + (f"<br><small>Contact: {E(q['contact'])}</small>" if q['contact'] else "")
                 + f"<form method=post action=/admin/reply><input type=hidden name=id value={q['id']}><textarea name=reply placeholder='Reply shown inside the app'>{E(q['reply'] or '')}</textarea>"
                 + "<button>Save reply</button></form></div>")
    h.append("<h2>Feedback by card</h2><table><tr><th>card<th>verdict<th>n</tr>" + "".join(f"<tr><td>{E(r['card'])}<td>{r['verdict']}<td>{r['n']}</tr>" for r in s["feedback_by_card"]) + "</table>")
    notes = [f for f in store.rows("feedback", 100) if f["note"]]
    h.append("<h2>Feedback notes</h2>" + "".join(f"<div class=card><b>{E(f['card'])}</b> · {f['verdict']} · {_when(f['ts'])}<br>{E(f['note'])}</div>" for f in notes))
    h.append("<h2>Most used</h2><table><tr><th>kind<th>name<th>n</tr>" + "".join(f"<tr><td>{E(r['kind'])}<td>{E(r['name'])}<td>{r['n']}</tr>" for r in s["top_events"]) + "</table>")
    h.append("<h2>Recent birth details</h2><table><tr><th>when<th>date<th>time<th>place</tr>" + "".join(f"<tr><td>{_when(r['ts'])}<td>{E(r['bdate'])}<td>{E(r['btime'])}<td>{E(r['place'])}</tr>" for r in store.rows("profiles", 100)) + "</table>")
    return HTMLResponse("".join(h))


@router.post("/admin/login")
def admin_login(key: str = Form("")):
    if not _ok(key):
        time.sleep(1)
        return RedirectResponse("/admin", 303)
    r = RedirectResponse("/admin", 303)
    r.set_cookie("adm", key, httponly=True, secure=True, samesite="strict", max_age=60 * 60 * 24 * 30)
    return r


@router.post("/admin/reply")
def admin_reply(id: int = Form(...), reply: str = Form(""), c: str | None = Cookie(default=None, alias="adm")):
    if not _ok(c):
        raise HTTPException(403, "no")
    store.set_reply(id, reply)
    return RedirectResponse("/admin", 303)


@router.get("/admin/export.csv")
def admin_export(t: str, c: str | None = Cookie(default=None, alias="adm")):
    if not _ok(c) or t not in ("profiles", "events", "feedback", "questions"):
        raise HTTPException(403, "no")
    rows = store.rows(t, 100000)
    out = io.StringIO()
    if rows:
        w = csv.DictWriter(out, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return Response("\ufeff" + out.getvalue(), media_type="text/csv; charset=utf-8", headers={"Content-Disposition": f'attachment; filename="{t}.csv"'})


PRIV = {
 "en": ("Privacy", [
  "Jyotishya works without an account. Panchang and charts are calculated for the details you type.",
  "If you tap Allow on the first screen, the app saves on our private server: the birth date, time and place you use for a chart, and which parts of the app you open. Nothing else is read from your phone.",
  "If you use Ask a question, your question, the category, the birth details if you tick the box and the contact you choose to add are saved and read by the astrologer to reply inside the app.",
  "If you tap Was this right, your tap and note are saved.",
  "These records are used only to answer you and to improve the app. They are not sold or shown to anyone else, and no advertising is used.",
  "Records are linked only to a random id made on your phone, not to your name. To have your records deleted, send the astrologer a message through Ask a question with the words Delete my records, or write to the contact given on the app's store page.",
  "You can switch recording off at any time in Info, About. Readings are tendencies, not predictions, and are not medical, legal or financial advice."]),
 "kn": ("ಗೌಪ್ಯತೆ", [
  "ಜ್ಯೋತಿಷ್ಯ ಆ್ಯಪ್ ಖಾತೆ ಇಲ್ಲದೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ. ನೀವು ನೀಡುವ ವಿವರಗಳಿಗೆ ಪಂಚಾಂಗ ಮತ್ತು ಜಾತಕ ಲೆಕ್ಕ ಹಾಕಲಾಗುತ್ತದೆ.",
  "ಮೊದಲ ಪರದೆಯಲ್ಲಿ ‘ಒಪ್ಪುತ್ತೇನೆ’ ಒತ್ತಿದರೆ, ಜಾತಕಕ್ಕೆ ನೀವು ಬಳಸುವ ಜನ್ಮ ದಿನಾಂಕ, ಸಮಯ, ಸ್ಥಳ ಮತ್ತು ಆ್ಯಪ್‌ನ ಯಾವ ಭಾಗಗಳನ್ನು ತೆರೆಯುತ್ತೀರಿ ಎಂಬುದನ್ನು ನಮ್ಮ ಖಾಸಗಿ ಸರ್ವರ್‌ನಲ್ಲಿ ಉಳಿಸಲಾಗುತ್ತದೆ. ನಿಮ್ಮ ಫೋನ್‌ನಿಂದ ಬೇರೇನೂ ಓದುವುದಿಲ್ಲ.",
  "‘ಪ್ರಶ್ನೆ ಕೇಳಿ’ ಬಳಸಿದರೆ, ನಿಮ್ಮ ಪ್ರಶ್ನೆ, ವಿಭಾಗ, ಆರಿಸಿದರೆ ಜನ್ಮ ವಿವರ ಮತ್ತು ನೀವು ನೀಡಿದ ಸಂಪರ್ಕ ವಿವರ ಉಳಿಸಲ್ಪಟ್ಟು, ಜ್ಯೋತಿಷಿ ಆ್ಯಪ್‌ನಲ್ಲೇ ಉತ್ತರಿಸಲು ಓದುತ್ತಾರೆ.",
  "‘ಇದು ಸರಿಯಾಗಿತ್ತೇ’ ಒತ್ತಿದರೆ, ನಿಮ್ಮ ಆಯ್ಕೆ ಮತ್ತು ಟಿಪ್ಪಣಿ ಉಳಿಯುತ್ತದೆ.",
  "ಈ ದಾಖಲೆಗಳನ್ನು ನಿಮಗೆ ಉತ್ತರಿಸಲು ಮತ್ತು ಆ್ಯಪ್ ಸುಧಾರಿಸಲು ಮಾತ್ರ ಬಳಸಲಾಗುತ್ತದೆ. ಮಾರಾಟ ಮಾಡುವುದಿಲ್ಲ, ಬೇರೆಯವರಿಗೆ ತೋರಿಸುವುದಿಲ್ಲ, ಜಾಹೀರಾತು ಇಲ್ಲ.",
  "ದಾಖಲೆಗಳು ನಿಮ್ಮ ಹೆಸರಿಗೆ ಅಲ್ಲ, ನಿಮ್ಮ ಫೋನ್‌ನಲ್ಲಿ ಮಾಡಿದ ಯಾದೃಚ್ಛಿಕ ಸಂಖ್ಯೆಗೆ ಮಾತ್ರ ಜೋಡಿಸಲ್ಪಡುತ್ತವೆ. ದಾಖಲೆ ಅಳಿಸಲು ‘ಪ್ರಶ್ನೆ ಕೇಳಿ’ಯಲ್ಲಿ ‘ನನ್ನ ದಾಖಲೆ ಅಳಿಸಿ’ ಎಂದು ಬರೆಯಿರಿ.",
  "ಮಾಹಿತಿ, ಬಗ್ಗೆ ವಿಭಾಗದಲ್ಲಿ ಯಾವಾಗ ಬೇಕಾದರೂ ದಾಖಲೆ ನಿಲ್ಲಿಸಬಹುದು. ಫಲಗಳು ಪ್ರವೃತ್ತಿಗಳು, ಭವಿಷ್ಯ ಅಲ್ಲ; ವೈದ್ಯಕೀಯ, ಕಾನೂನು ಅಥವಾ ಹಣಕಾಸು ಸಲಹೆಯೂ ಅಲ್ಲ."]),
}


@router.get("/privacy")
def privacy():
    b = PAGE
    for k in ("kn", "en"):
        t, ps = PRIV[k]
        b += f"<h2>{t}</h2>" + "".join(f"<p>{E(p)}</p>" for p in ps)
    return HTMLResponse(b)
