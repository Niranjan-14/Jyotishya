"""Ashtakavarga: Bhinnashtakavarga (7 planets + Lagna) and Sarvashtakavarga, classical BPHS tables."""
import astro as A

PL = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
SRC = PL + ["Lagna"]
# for each planet: houses (counted from the contributing source) in which a bindu is given
T = {
 "Sun": [[1,2,4,7,8,9,10,11],[3,6,10,11],[1,2,4,7,8,9,10,11],[3,5,6,9,10,11,12],[5,6,9,11],[6,7,12],[1,2,4,7,8,9,10,11],[3,4,6,10,11,12]],
 "Moon": [[3,6,7,8,10,11],[1,3,6,7,10,11],[2,3,5,6,9,10,11],[1,3,4,5,7,8,10,11],[1,4,7,8,10,11,12],[3,4,5,7,9,10,11],[3,5,6,11],[3,6,10,11]],
 "Mars": [[3,5,6,10,11],[3,6,11],[1,2,4,7,8,10,11],[3,5,6,11],[6,10,11,12],[6,8,11,12],[1,4,7,8,9,10,11],[1,3,6,10,11]],
 "Mercury": [[5,6,9,11,12],[2,4,6,8,10,11],[1,2,4,7,8,9,10,11],[1,3,5,6,9,10,11,12],[6,8,11,12],[1,2,3,4,5,8,9,11],[1,2,4,7,8,9,10,11],[1,2,4,6,8,10,11]],
 "Jupiter": [[1,2,3,4,7,8,9,10,11],[2,5,7,9,11],[1,2,4,7,8,10,11],[1,2,4,5,6,9,10,11],[1,2,3,4,7,8,10,11],[2,5,6,9,10,11],[3,5,6,12],[1,2,4,5,6,7,9,10,11]],
 "Venus": [[8,11,12],[1,2,3,4,5,8,9,11,12],[3,4,6,9,11,12],[3,5,6,9,11],[5,8,9,10,11],[1,2,3,4,5,8,9,10,11],[3,4,5,8,9,10,11],[1,2,3,4,5,8,9,11]],
 "Saturn": [[1,2,4,7,8,10,11],[3,6,11],[3,5,6,10,11,12],[6,8,9,10,11,12],[5,6,11,12],[6,11,12],[3,5,6,11],[1,3,4,6,10,11]],
}
TOTALS = {"Sun": 48, "Moon": 49, "Mars": 39, "Mercury": 54, "Jupiter": 56, "Venus": 52, "Saturn": 39}
for _p, _rows in T.items():
    assert sum(len(r) for r in _rows) == TOTALS[_p], _p


def compute(lons: dict, lagna_rasi: int):
    """lons: sidereal longitudes keyed by planet name; returns bav (per planet, 12 rasi), sav (12), lagna bav."""
    pos = [A.rasi_of(lons[p]) for p in PL] + [lagna_rasi]
    bav = {}
    for p in PL + ["Lagna"]:
        if p == "Lagna":
            continue
        row = [0] * 12
        for si, houses in enumerate(T[p]):
            for h in houses:
                row[(pos[si] + h - 1) % 12] += 1
        bav[p] = row
    sav = [sum(bav[p][r] for p in PL) for r in range(12)]
    return {"bav": bav, "sav": sav, "total": sum(sav)}
