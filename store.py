"""Private records kept on our own server (SQLite): birth details a user chose to share, which features were used,
feedback taps and questions asked.  No account or login; a random device id made on the phone links a person's own rows.
The data folder must be on a persistent disk (env DATA_DIR) or the records vanish at each deploy."""
import os
import sqlite3
import threading
import time
from pathlib import Path

_lock = threading.RLock()
_db = None


def _path():
    d = os.environ.get("DATA_DIR") or ("/data" if os.path.isdir("/data") and os.access("/data", os.W_OK) else str(Path(__file__).resolve().parent / "data"))
    Path(d).mkdir(parents=True, exist_ok=True)
    return str(Path(d) / "records.db")


def db():
    global _db
    if _db is None:
        with _lock:
            if _db is None:
                c = sqlite3.connect(_path(), check_same_thread=False)
                c.row_factory = sqlite3.Row
                c.executescript("""
                CREATE TABLE IF NOT EXISTS profiles(id INTEGER PRIMARY KEY, ts INTEGER, device TEXT, bdate TEXT, btime TEXT, place TEXT, lat REAL, lon REAL, lang TEXT);
                CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, ts INTEGER, device TEXT, kind TEXT, name TEXT);
                CREATE TABLE IF NOT EXISTS feedback(id INTEGER PRIMARY KEY, ts INTEGER, device TEXT, card TEXT, verdict TEXT, note TEXT);
                CREATE TABLE IF NOT EXISTS questions(id INTEGER PRIMARY KEY, ts INTEGER, device TEXT, category TEXT, text TEXT, contact TEXT,
                    bdate TEXT, btime TEXT, place TEXT, lang TEXT, reply TEXT, replied_ts INTEGER);
                CREATE INDEX IF NOT EXISTS ev_dev ON events(device, ts);
                """)
                c.commit()
                _db = c
    return _db


def _clip(s, n):
    return (str(s) if s is not None else "")[:n]


def over_limit(device, per_day=300):
    since = int(time.time()) - 86400
    with _lock:
        n = db().execute("SELECT (SELECT COUNT(*) FROM events WHERE device=? AND ts>?)+(SELECT COUNT(*) FROM feedback WHERE device=? AND ts>?)+(SELECT COUNT(*) FROM questions WHERE device=? AND ts>?)",
                         (device, since, device, since, device, since)).fetchone()[0]
    return n >= per_day


def add_profile(device, bdate, btime, place, lat, lon, lang):
    with _lock:
        c = db()
        # one row per device and identical birth details
        if c.execute("SELECT 1 FROM profiles WHERE device=? AND bdate=? AND btime=? AND place=?", (device, bdate, btime, place)).fetchone():
            return
        c.execute("INSERT INTO profiles(ts,device,bdate,btime,place,lat,lon,lang) VALUES(?,?,?,?,?,?,?,?)",
                  (int(time.time()), device, _clip(bdate, 10), _clip(btime, 5), _clip(place, 120), lat, lon, _clip(lang, 3)))
        c.commit()


def add_event(device, kind, name):
    with _lock:
        c = db()
        c.execute("INSERT INTO events(ts,device,kind,name) VALUES(?,?,?,?)", (int(time.time()), device, _clip(kind, 30), _clip(name, 80)))
        c.commit()


def add_feedback(device, card, verdict, note):
    with _lock:
        c = db()
        c.execute("INSERT INTO feedback(ts,device,card,verdict,note) VALUES(?,?,?,?,?)",
                  (int(time.time()), device, _clip(card, 60), _clip(verdict, 10), _clip(note, 500)))
        c.commit()


def add_question(device, category, text, contact, bdate, btime, place, lang):
    with _lock:
        c = db()
        c.execute("INSERT INTO questions(ts,device,category,text,contact,bdate,btime,place,lang) VALUES(?,?,?,?,?,?,?,?,?)",
                  (int(time.time()), device, _clip(category, 30), _clip(text, 1000), _clip(contact, 80),
                   _clip(bdate, 10), _clip(btime, 5), _clip(place, 120), _clip(lang, 3)))
        c.commit()


def replies(device):
    with _lock:
        rows = db().execute("SELECT id,ts,category,text,reply,replied_ts FROM questions WHERE device=? ORDER BY id DESC LIMIT 30", (device,)).fetchall()
    return [dict(r) for r in rows]


def set_reply(qid, reply):
    with _lock:
        c = db()
        c.execute("UPDATE questions SET reply=?, replied_ts=? WHERE id=?", (_clip(reply, 2000), int(time.time()), qid))
        c.commit()


def rows(table, limit=500):
    assert table in ("profiles", "events", "feedback", "questions")
    with _lock:
        return [dict(r) for r in db().execute(f"SELECT * FROM {table} ORDER BY id DESC LIMIT ?", (limit,)).fetchall()]


def stats():
    with _lock:
        c = db()
        out = {t: c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("profiles", "events", "feedback", "questions")}
        out["devices"] = c.execute("SELECT COUNT(DISTINCT device) FROM (SELECT device FROM events UNION SELECT device FROM profiles UNION SELECT device FROM questions)").fetchone()[0]
        out["unanswered"] = c.execute("SELECT COUNT(*) FROM questions WHERE reply IS NULL").fetchone()[0]
        out["top_events"] = [dict(r) for r in c.execute("SELECT kind,name,COUNT(*) n FROM events GROUP BY kind,name ORDER BY n DESC LIMIT 25").fetchall()]
        out["feedback_by_card"] = [dict(r) for r in c.execute("SELECT card,verdict,COUNT(*) n FROM feedback GROUP BY card,verdict ORDER BY card").fetchall()]
    return out
