"""Two-planet conjunctions from Phaladeepika (Mantreswara; V. Subrahmanya Sastri's translation), Adhyaya XVIII,
slokas 1-5, book pp.184-186 (read from the second scan, 2015_92117).  The book gives results for 20 of the 21 pairs;
Moon + Saturn is left out on purpose (the line concerns a parent's marital history).  Trade lines are worded as
skills and tendencies, not as fixed occupations; coarse labels (thief, sinner, a dealer in women or liquor) are not used.
Sloka 5 also says: when more than two planets share a house, combine the results of the pairs they contain.
That rule is what the 'three or more planets together' card follows."""
import grahabhava as G
from dashaphala import KN as PKN

T = G.T
T.update({
 "craft_skill": ("ಕರಕುಶಲ ಮತ್ತು ಲೋಹ-ಮಣ್ಣಿನ ಕೆಲಸದಲ್ಲಿ ಕುಶಲ", "skilled in crafts and metal or earthen work"),
 "helpful": ("ಇತರರಿಗೆ ಸಹಾಯ ಮಾಡುವ ಆಸಕ್ತಿ", "keen to help others"),
 "perform_work": ("ಕಲೆ ಅಥವಾ ಕೌಶಲದಿಂದ ಆದಾಯ", "earns through performance or skilled use of tools"),
 "fickle_care": ("ಚಂಚಲ ಮನಸ್ಸು — ಎಚ್ಚರ", "area needing care: a fickle mind"),
 "marriage_gain": ("ವಿವಾಹದಿಂದ ಧನ ಲಾಭ", "financial gain linked to marriage"),
 "tools_trade": ("ಉಪಕರಣ ಮತ್ತು ಮಣ್ಣಿನ ಪಾತ್ರೆಗಳ ವ್ಯವಹಾರ", "trade in tools and earthenware"),
 "herb_trade": ("ಗಿಡಮೂಲಿಕೆ ಮತ್ತು ಔಷಧ ವ್ಯವಹಾರದಲ್ಲಿ ಕುಶಲ", "skilled in herbs, oils and medicines"),
})
PAIRS = {  # (a, b): (sloka, page, tags)
 ("Sun", "Moon"): (1, 184, "craft_skill kushala"),
 ("Sun", "Mars"): (1, 184, "conduct_care"),
 ("Sun", "Mercury"): (1, 184, "buddhi kirti sukhi"),
 ("Sun", "Jupiter"): (1, 184, "harsh helpful"),
 ("Sun", "Venus"): (1, 184, "perform_work"),
 ("Sun", "Saturn"): (1, 184, "craft_skill"),
 ("Moon", "Mars"): (2, 184, "tools_trade parent_care"),
 ("Moon", "Mercury"): (2, 184, "sweet_speech buddhi kirti"),
 ("Moon", "Jupiter"): (2, 185, "enemies_win fickle_care kula_khyati dhani"),
 ("Moon", "Venus"): (2, 185, "craft_skill"),
 ("Mars", "Mercury"): (3, 185, "herb_trade sahasi"),
 ("Mars", "Jupiter"): (3, 185, "authority_role dhani"),
 ("Mars", "Venus"): (3, 185, "kushala conduct_care"),
 ("Mars", "Saturn"): (3, 185, "comfort_care deceit_care hate_care"),
 ("Mercury", "Jupiter"): (4, 185, "arts"),
 ("Mercury", "Venus"): (4, 185, "vakta property authority_role"),
 ("Mercury", "Saturn"): (4, 186, "deceit_care conduct_care"),
 ("Jupiter", "Venus"): (4, 186, "pandita dhani guni"),
 ("Jupiter", "Saturn"): (4, 186, "craft_skill"),
 ("Venus", "Saturn"): (5, 186, "eye_care marriage_gain arts"),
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
            if sign[pa] != sign[pb] or (pa, pb) not in PAIRS:
                continue
            sl, pg, tags = PAIRS[(pa, pb)]
            tl = tags.split()
            out.append({"pair": f"{PKN[pa]} + {PKN[pb]}" if kn else f"{pa} + {pb}", "house": (sign[pa] - lagna) % 12 + 1,
                        "good": [T[t][i] for t in tl if not t.endswith("_care")],
                        "care": [T[t][i] for t in tl if t.endswith("_care")],
                        "source": f"{'ಫಲದೀಪಿಕಾ' if kn else 'Phaladeepika'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XVIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
