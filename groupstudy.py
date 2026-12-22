"""House-wise reading of three or more planets together in one sign.
Nothing here is a new rule.  It lines up, for each planet in the group, the book results the app already holds:
  - Brihat Parashara Hora Shastra ch. 24 (the lord of each house it rules, placed in this house) via bhavesha,
  - Phaladeepika / Brihat Jataka (the planet placed in this house) via grahabhava,
  - Jataka Parijata / Brihat Jataka (the combination itself) via the conjunction list.
Lordship of the dusthanas (6, 8, 12) is noted as 'mixed results', which is the usual reading of such lords."""
from dashaphala import LORD, KN as PKN

ORDER = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]


def compute(lons, lagna, bhavesha, grahabhava, conjunctions, lang="en"):
    kn = lang == "kn"
    nm = lambda p: PKN[p] if kn else p
    sign = {p: int(lons[p] // 30) % 12 for p in ORDER if p in lons}
    out = []
    for s in sorted(set(sign.values())):
        ps = [p for p in ORDER if sign.get(p) == s]
        if len(ps) < 3:
            continue
        h = (s - lagna) % 12 + 1
        names = {nm(p) for p in ps}
        together = []
        for c in conjunctions:
            members = {x.strip() for x in c["pair"].split("+")}
            if members <= names and len(members) >= 2:
                together.append({"pair": c["pair"], "good": c["good"], "care": c["care"]})
        mem = []
        for p in ps:
            rules = [x for x in range(1, 13) if LORD[(lagna + x - 1) % 12] == p]
            lord_res = [b for b in bhavesha if b["house"] in rules and b["in_house"] == h]
            own = next((g for g in grahabhava if g["key"] == p and g["house"] == h), None)
            good, care = [], []
            for b in lord_res:
                good += b["good"]; care += b["care"]
            if own:
                good += own["good"]; care += own["care"]
            seen = set()
            good = [x for x in good if not (x in seen or seen.add(x))]
            seen = set()
            care = [x for x in care if not (x in seen or seen.add(x))]
            mem.append({"planet": nm(p), "key": p, "rules": rules, "dusthana": [x for x in rules if x in (6, 8, 12)],
                        "good": good, "care": care})
        out.append({"house": h, "planets": [nm(p) for p in ps], "own_lord_in": LORD[(lagna + h - 1) % 12] in ps,
                    "together": together, "members": mem})
    return out
