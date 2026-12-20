"""Four-planet conjunctions (Chaturgraha yoga: four planets in the same sign) from Jataka Parijata
(Vaidyanatha Dikshita; English translation by V. Subrahmanya Sastri), Adhyaya VIII, slokas 15-25, book pp.509-516.
Of the 35 combinations the book lists, 31 whose text is clear in the scan are encoded. Not encoded: Sun, Moon, Mars
and Venus (text lost in the scan), and the Moon-Mars-Venus-Saturn, Mars-Mercury-Venus-Saturn and
Mars-Jupiter-Venus-Saturn combinations, which the book itself leaves out of the text.
Lines about deformity, blindness and similar are dropped; everything is worded as tendencies."""
import trigraha as TG
from dashaphala import KN as PKN

T = TG.T
T.setdefault("mind_care", ("ಮಾನಸಿಕ ಚಿಂತೆ — ಎಚ್ಚರ", "area needing care: mental worry"))
_S = TG._S
RAW = [  # (planets, tags)
 ("SuMoMaMe", "health_care"),
 ("SuMoMaJu", "dhani kirti buddhi rajapriya strong_body"),
 ("SuMoMaSa", "chanchala wander money_care"),
 ("SuMoMeJu", "child_sukha dhani punya kirti strong_body dani"),
 ("SuMoMeVe", "vakta"),
 ("SuMoMeSa", "money_care conduct_care"),
 ("SuMoJuVe", "wander rajapriya bhogi"),
 ("SuMoJuSa", "dhani child_sukha handsome spouse_care"),
 ("SuMoVeSa", "health_care mind_care conduct_care"),
 ("SuMaMeJu", "strong_body spouse_care money_care eye_care wander"),
 ("SuMaMeVe", "conduct_care"),
 ("SuMaMeSa", "authority_role sensual conduct_care"),
 ("SuMaJuVe", "authority_role kirti mani dhani"),
 ("SuMaJuSa", "money_care wander bandhu"),
 ("SuMaVeSa", "humiliation_care conduct_care"),
 ("SuMeJuVe", "dhani kirti authority_role"),
 ("SuMeJuSa", "krodhi stubborn conduct_care"),
 ("SuMeVeSa", "handsome satya punya"),
 ("SuJuVeSa", "arts sahasi authority_role"),
 ("MoMaMeJu", "rajapriya pandita authority_role"),
 ("MoMaMeVe", "child_sukha buddhi sukhi"),
 ("MoMaMeSa", "sahasi"),
 ("MoMaJuVe", "conduct_care idle_care lobhi"),
 ("MoMaJuSa", "dhira sahasi sukhi pandita"),
 ("MoMeJuVe", "pandita kirti dhani"),
 ("MoMeJuSa", "dhani dani bandhu"),
 ("MoMeVeSa", "shatru_care conduct_care"),
 ("MoJuVeSa", "comfort_care dharma_care nishthura"),
 ("MaMeJuVe", "dhani humiliation_care"),
 ("MaMeJuSa", "health_care money_care"),
 ("MeJuVeSa", "dhani pandita sushila"),
]
QUADS = {frozenset(_S[k[i:i + 2]] for i in (0, 2, 4, 6)): tg for k, tg in RAW}
assert len(QUADS) == 31
ORDER = TG.ORDER


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    sign = {p: int(lons[p] // 30) % 12 for p in ORDER}
    out = []
    for key, tg in QUADS.items():
        ps = [p for p in ORDER if p in key]
        if len({sign[p] for p in ps}) != 1:
            continue
        tl = tg.split()
        out.append({"pair": " + ".join(PKN[p] if kn else p for p in ps), "house": (sign[ps[0]] - lagna) % 12 + 1,
                    "good": [T[t][i] for t in tl if not t.endswith("_care")],
                    "care": [T[t][i] for t in tl if t.endswith("_care")],
                    "source": f"{'ಜಾತಕ ಪಾರಿಜಾತ' if kn else 'Jataka Parijata'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} VIII, {'ಶ್ಲೋ' if kn else 'sl.'} 15–25, {'ಪು.' if kn else 'p.'} 509–516"})
    return out
