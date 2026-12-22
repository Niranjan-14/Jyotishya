"""Jaimini Chara dasha, computed as set out in K. N. Rao, "Predicting through Jaimini's Chara Dasha", ch. 3, 4 and 6.
Order: from the Lagna, forward for Aries, Leo, Virgo, Libra, Aquarius, Pisces Lagnas, backward for the others.
Years: count from the sign to its lord (forward for Aries, Taurus, Gemini, Libra, Scorpio, Sagittarius; backward for the rest),
less one year; lord in its own sign gives 12. Scorpio (Mars/Ketu) and Aquarius (Saturn/Rahu) follow the dual-lord rules.
No extra year for exaltation or debility, no fractions; a sign gets 1 to 12 years. Sub-periods: 12 per dasha, each lasting as
many months as the dasha has years, in the order of the table in ch. 4 (the sign's own sub-period comes last).
Only the periods and the area of life each sign stands for are shown; no events are predicted."""
from datetime import datetime, timedelta
from dashaphala import KN as PKN, LORD
import names as N
from lifeareas import AREA

DIRECT_LAGNA = {0, 4, 5, 6, 10, 11}
FORWARD_COUNT = {0, 1, 2, 6, 7, 8}
SUB_DIRECT = {0, 4, 5, 6, 10, 11}
YEAR = 365.25


def _years(sign, lons, sg):
    fwd = sign in FORWARD_COUNT
    def yrs_to(to):
        if to == sign:
            return 12
        n = ((to - sign) % 12 if fwd else (sign - to) % 12) + 1
        return max(n - 1, 1)
    if sign == 7 or sign == 10:
        a, b = ("Mars", "Ketu") if sign == 7 else ("Saturn", "Rahu")
        if sg[a] == sign and sg[b] == sign:
            return 12
        if sg[a] == sign:
            return yrs_to(sg[b])
        if sg[b] == sign:
            return yrs_to(sg[a])
        def comp(p):
            others = [q for q in sg if q not in (a, b) and sg[q] == sg[p]]
            return len(others)
        ca, cb = comp(a), comp(b)
        if ca != cb:
            win = a if ca > cb else b
        else:
            win = a if lons[a] % 30 >= lons[b] % 30 else b
        return yrs_to(sg[win])
    return yrs_to(sg[LORD[sign]])


def compute(lons, lagna, birth, lang="en", now=None):
    kn = lang == "kn"
    i = 0 if kn else 1
    rs = lambda s: (N.RASI_KN if kn else N.RASI_EN)[s]
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    step = 1 if lagna in DIRECT_LAGNA else -1
    order = [(lagna + step * k) % 12 for k in range(12)]
    now = now or datetime.now()
    t = birth
    out = []
    for s in order:
        y = _years(s, lons, sg)
        end = t + timedelta(days=y * YEAR)
        sub = []
        d = 1 if s in SUB_DIRECT else -1
        seq = [(s + d * k) % 12 for k in range(1, 13)]
        sl = y * YEAR / 12
        st = t
        for q in seq:
            e = st + timedelta(days=sl)
            sub.append({"sign": rs(q), "start": st.date().isoformat(), "end": e.date().isoformat()})
            st = e
        house = (s - lagna) % 12 + 1
        occ = [(PKN[p] if kn else p) for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu") if sg[p] == s]
        out.append({"sign": rs(s), "years": y, "start": t.date().isoformat(), "end": end.date().isoformat(),
                    "house": house, "area": AREA[house][i], "planets": occ, "sub": sub,
                    "now": t <= now < end})
        t = end
    return {"periods": out, "cycle_end": t.date().isoformat()}
