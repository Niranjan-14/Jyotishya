"""Two-planet conjunctions (planets in the same sign) from Jataka Parijata (Vaidyanatha Dikshita; English
translation by V. Subrahmanya Sastri, Ranjan Publications edition), Adhyaya VIII, slokas 1-5, book pp.495-499.
The book itself says these results are general and apply to a conjunction in any of the 12 houses.
Rahu and Ketu are not covered by this passage. Three-planet and larger conjunctions are not encoded yet."""
import grahabhava as G
from dashaphala import KN as PKN

T = G.T
PAIRS = {  # (planet a, planet b): (sloka, page, tags)
 ("Sun", "Moon"): (1, 495, "kushala"),
 ("Sun", "Mars"): (1, 495, "kirti strong_body sahasi conduct_care"),
 ("Sun", "Mercury"): (1, 495, "pandita handsome strong_body chanchala"),
 ("Sun", "Jupiter"): (1, 495, "bhakta uddyami rajapriya dhani"),
 ("Sun", "Venus"): (2, 496, "buddhi bandhu"),
 ("Sun", "Saturn"): (2, 496, "shatru_care judgement_care"),
 ("Moon", "Mars"): (2, 496, "sahasi kula_khyati dharmika dhani"),
 ("Moon", "Mercury"): (2, 496, "dharmika pandita guni"),
 ("Moon", "Jupiter"): (3, 497, "buddhi dharmika"),
 ("Moon", "Venus"): (3, 497, "conduct_care kushala"),
 ("Moon", "Saturn"): (3, 497, "spouse_care parent_care money_care"),
 ("Mars", "Mercury"): (3, 497, "vakta vaidya kushala"),
 ("Mars", "Jupiter"): (4, 498, "pandita mani buddhi"),
 ("Mars", "Venus"): (4, 498, "kushala conduct_care"),
 ("Mars", "Saturn"): (4, 498, "krodhi judgement_care"),
 ("Mercury", "Jupiter"): (4, 498, "vakta handsome dhani sushila"),
 ("Mercury", "Venus"): (5, 498, "pandita bhogi"),
 ("Mercury", "Saturn"): (5, 499, "pandita dhani sushila"),
 ("Jupiter", "Venus"): (5, 499, "uddyami rajapriya buddhi"),
 ("Jupiter", "Saturn"): (5, 499, "kushala"),
 ("Venus", "Saturn"): (5, 499, "dhani strong_body"),
}
ORDER = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    sign = {p: int(lons[p] // 30) % 12 for p in ORDER}
    out = []
    for a in range(7):
        for b in range(a + 1, 7):
            pa, pb = ORDER[a], ORDER[b]
            if sign[pa] != sign[pb]:
                continue
            sl, pg, tags = PAIRS[(pa, pb)]
            tl = tags.split()
            h = (sign[pa] - lagna) % 12 + 1
            out.append({"pair": f"{PKN[pa]} + {PKN[pb]}" if kn else f"{pa} + {pb}", "house": h,
                        "good": [T[t][i] for t in tl if not t.endswith("_care")],
                        "care": [T[t][i] for t in tl if t.endswith("_care")],
                        "source": f"{'ಜಾತಕ ಪಾರಿಜಾತ' if kn else 'Jataka Parijata'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} VIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
