"""Three-planet conjunctions (Trigraha yoga: three planets in the same sign) from Jataka Parijata
(Vaidyanatha Dikshita; English translation by V. Subrahmanya Sastri, Ranjan Publications edition),
Adhyaya VIII, slokas 6-14, book pp.500-507 (35 combinations of the seven planets).
The book says these results are general and apply in any of the 12 houses.
Lines about matricide, birth status and similar are left out; everything is worded as tendencies.
Combinations that include Rahu or Ketu, and four or more planets, are not encoded."""
import grahabhava as G
from dashaphala import KN as PKN

T = G.T
T.update({
 "deceit_care": ("ವಂಚನೆ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "area needing care: honesty in dealings"),
 "kin_care": ("ಬಂಧು-ಮಿತ್ರರ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: relatives and friends"),
 "arts": ("ಕಲೆ-ಸಂಗೀತದಲ್ಲಿ ಒಲವು", "inclined to arts and music"),
})
_S = {"Su": "Sun", "Mo": "Moon", "Ma": "Mars", "Me": "Mercury", "Ju": "Jupiter", "Ve": "Venus", "Sa": "Saturn"}
# (planets, sloka, page, tags)
RAW = [
 ("SuMoMa", 6, 500, "enemies_win dhani buddhi"),
 ("SuMoMe", 6, 500, "authority_role pandita kirti"),
 ("SuMoJu", 6, 500, "guni pandita rajapriya"),
 ("SuMoVe", 6, 500, "conduct_care krodhi shatru_care dhani"),
 ("SuMoSa", 7, 501, "conduct_care videsha deceit_care"),
 ("SuMaMe", 7, 501, "comfort_care child_sukha dhani"),
 ("SuMaJu", 7, 501, "authority_role"),
 ("SuMaVe", 7, 501, "eye_care sensual dhani"),
 ("SuMaSa", 8, 502, "kin_care judgement_care dhani health_care"),
 ("SuMeJu", 8, 502, "buddhi pandita dhani"),
 ("SuMeVe", 8, 502, "pandita sukhi"),
 ("SuMeSa", 8, 502, "relation_care money_care conduct_care"),
 ("SuJuVe", 9, 503, "child_sukha buddhi eye_care dhani"),
 ("SuJuSa", 9, 503, "fearless rajapriya sattvika"),
 ("SuVeSa", 9, 503, "conduct_care stubborn"),
 ("MoMaMe", 9, 503, "conduct_care"),
 ("MoMaJu", 10, 503, "speech_care handsome"),
 ("MoMaVe", 10, 504, "child_care wander"),
 ("MoMaSa", 10, 504, "chanchala conduct_care"),
 ("MoMeJu", 10, 504, "dhani kirti rajapriya"),
 ("MoMeVe", 11, 504, "pandita mani"),
 ("MoMeSa", 11, 504, "dani rajapriya sushila"),
 ("MoJuVe", 11, 504, "buddhi child_sukha arts"),
 ("MoJuSa", 11, 504, "gnani rajapriya conduct_care"),
 ("MoVeSa", 12, 505, "pandita rajapriya janapriya"),
 ("MaMeJu", 12, 505, "arts"),
 ("MaMeVe", 12, 505, "health_care chanchala"),
 ("MaMeSa", 12, 505, "servitude eye_care wander"),
 ("MaJuVe", 13, 506, "rajapriya child_sukha sukhi"),
 ("MaJuSa", 13, 506, "health_care conduct_care"),
 ("MaVeSa", 13, 506, "videsha"),
 ("MeJuVe", 13, 507, "enemies_win kirti authority_role"),
 ("MeJuSa", 14, 507, "sukhi sampat"),
 ("MeVeSa", 14, 507, "deceit_care conduct_care"),
 ("JuVeSa", 14, 507, "buddhi kirti sukhi"),
]
TRIOS = {frozenset(_S[k[i:i + 2]] for i in (0, 2, 4)): (sl, pg, tg) for k, sl, pg, tg in RAW}
assert len(TRIOS) == 35
ORDER = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    sign = {p: int(lons[p] // 30) % 12 for p in ORDER}
    out = []
    for key, (sl, pg, tg) in TRIOS.items():
        ps = [p for p in ORDER if p in key]
        if len({sign[p] for p in ps}) != 1:
            continue
        tl = tg.split()
        out.append({"pair": " + ".join(PKN[p] if kn else p for p in ps), "house": (sign[ps[0]] - lagna) % 12 + 1,
                    "good": [T[t][i] for t in tl if not t.endswith("_care")],
                    "care": [T[t][i] for t in tl if t.endswith("_care")],
                    "source": f"{'ಜಾತಕ ಪಾರಿಜಾತ' if kn else 'Jataka Parijata'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} VIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
