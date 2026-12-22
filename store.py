"""Private records: birth details a user chose to share, which features were used, feedback taps and questions asked.
No account or login; a random device id made on the phone links a person's own rows.
Storage: if the environment variable DATABASE_URL is set (a free Postgres such as Neon or Supabase) the records live there and
survive restarts.  Otherwise they go to a SQLite file under DATA_DIR, which only lasts if that folder is on a persistent disk."""
import os
import sqlite3
import threading
import time
from pathlib import Path

_lock = threading.RLock()
_lite = None
_ready = False
URL = os.environ.get("DATABASE_URL", "").strip()
if URL.startswith("postgres://"):
    URL = "postgresql://" + URL[len("postgres://"):]
PG = bool(URL)

_TABLES = [
    ("profiles", "ts BIGINT, device TEXT, bdate TEXT, btime TEXT, place TEXT, lat DOUBLE PRECISION, lon DOUBLE PRECISION, lang TEXT"),
    ("events", "ts BIGINT, device TEXT, kind TEXT, name TEXT"),
    ("feedback", "ts BIGINT, device TEXT, card TEXT, verdict TEXT, note TEXT"),
    ("questions", "ts BIGINT, device TEXT, category TEXT, text TEXT, contact TEXT, bdate TEXT, btime TEXT, place TEXT, lang TEXT, reply TEXT, replied_ts BIGINT"),
]


def _sqlite():
    global _lite
    if _lite is None:
        d = os.environ.get("DATA_DIR") or ("/data" if os.path.isdir("/data") and os.access("/data", os.W_OK) else str(Path(__file__).resolve().parent / "data"))
        Path(d).mkdir(parents=True, exist_ok=True)
        _lite = sqlite3.connect(str(Path(d) / "records.db"), check_same_thread=False)
        _lite.row_factory = sqlite3.Row
    return _lite


def _run(sql, params=(), fetch=None):
    """fetch: None (write), 'one' or 'all'.  SQL is written with ? placeholders."""
    global _ready
    with _lock:
        if PG:
            import psycopg
            from psycopg.rows import dict_row
            with psycopg.connect(URL, autocommit=True, row_factory=dict_row, connect_timeout=10) as c:
                if not _ready:
                    for t, cols in _TABLES:
                        c.execute(f"CREATE TABLE IF NOT EXISTS {t}(id SERIAL PRIMARY KEY, {cols})")
                    c.execute("CREATE INDEX IF NOT EXISTS ev_dev ON events(device, ts)")
                    _ready = True
                cur = c.execute(sql.replace("?", "%s"), params)
                if fetch == "one":
                    return cur.fetchone()
                if fetch == "all":
                    return cur.fetchall()
                return None
        c = _sqlite()
        if not _ready:
            for t, cols in _TABLES:
                c.execute(f"CREATE TABLE IF NOT EXISTS {t}(id INTEGER PRIMARY KEY, {cols})")
            c.execute("CREATE INDEX IF NOT EXISTS ev_dev ON events(device, ts)")
            c.commit()
            _ready = True
        cur = c.execute(sql, params)
        out = None
        if fetch == "one":
            r = cur.fetchone()
            out = dict(r) if r else None
        elif fetch == "all":
            out = [dict(r) for r in cur.fetchall()]
        c.commit()
        return out


def _clip(s, n):
    return (str(s) if s is not None else "")[:n]


def _n(row):
    return list(row.values())[0] if row else 0


def over_limit(device, per_day=300):
    since = int(time.time()) - 86400
    r = _run("SELECT (SELECT COUNT(*) FROM events WHERE device=? AND ts>?)+(SELECT COUNT(*) FROM feedback WHERE device=? AND ts>?)+(SELECT COUNT(*) FROM questions WHERE device=? AND ts>?) AS n",
             (device, since, device, since, device, since), "one")
    return _n(r) >= per_day


def add_profile(device, bdate, btime, place, lat, lon, lang):
    if _run("SELECT 1 AS x FROM profiles WHERE device=? AND bdate=? AND btime=? AND place=?", (device, _clip(bdate, 10), _clip(btime, 5), _clip(place, 120)), "one"):
        return
    _run("INSERT INTO profiles(ts,device,bdate,btime,place,lat,lon,lang) VALUES(?,?,?,?,?,?,?,?)",
         (int(time.time()), device, _clip(bdate, 10), _clip(btime, 5), _clip(place, 120), lat, lon, _clip(lang, 3)))


def add_event(device, kind, name):
    _run("INSERT INTO events(ts,device,kind,name) VALUES(?,?,?,?)", (int(time.time()), device, _clip(kind, 30), _clip(name, 80)))


def add_feedback(device, card, verdict, note):
    _run("INSERT INTO feedback(ts,device,card,verdict,note) VALUES(?,?,?,?,?)",
         (int(time.time()), device, _clip(card, 60), _clip(verdict, 10), _clip(note, 500)))


def add_question(device, category, text, contact, bdate, btime, place, lang):
    _run("INSERT INTO questions(ts,device,category,text,contact,bdate,btime,place,lang) VALUES(?,?,?,?,?,?,?,?,?)",
         (int(time.time()), device, _clip(category, 30), _clip(text, 1000), _clip(contact, 80),
          _clip(bdate, 10), _clip(btime, 5), _clip(place, 120), _clip(lang, 3)))


def replies(device):
    return _run("SELECT id,ts,category,text,reply,replied_ts FROM questions WHERE device=? ORDER BY id DESC LIMIT 30", (device,), "all")


def set_reply(qid, reply):
    _run("UPDATE questions SET reply=?, replied_ts=? WHERE id=?", (_clip(reply, 2000), int(time.time()), qid))


def rows(table, limit=500):
    assert table in ("profiles", "events", "feedback", "questions")
    return _run(f"SELECT * FROM {table} ORDER BY id DESC LIMIT ?", (limit,), "all")


def stats():
    out = {t: _n(_run(f"SELECT COUNT(*) AS n FROM {t}", (), "one")) for t in ("profiles", "events", "feedback", "questions")}
    out["devices"] = _n(_run("SELECT COUNT(DISTINCT device) AS n FROM (SELECT device FROM events UNION SELECT device FROM profiles UNION SELECT device FROM questions) AS d", (), "one"))
    out["unanswered"] = _n(_run("SELECT COUNT(*) AS n FROM questions WHERE reply IS NULL", (), "one"))
    out["top_events"] = _run("SELECT kind,name,COUNT(*) AS n FROM events GROUP BY kind,name ORDER BY n DESC LIMIT 25", (), "all")
    out["feedback_by_card"] = _run("SELECT card,verdict,COUNT(*) AS n FROM feedback GROUP BY card,verdict ORDER BY card", (), "all")
    out["storage"] = "postgres" if PG else "sqlite"
    return out
