"""Results of each dasha-and-bhukti (mahadasha lord + antardasha lord) from Jataka Parijata
(Vaidyanatha Dikshita; English translation by V. Subrahmanya Sastri, Ranjan Publications edition),
Adhyaya XVIII, slokas 62-167 (Vimshottari, 81 pairs).
The book states these results generally, without conditions on the chart, so they do not depend on the chart.
Lines about death are left out on purpose; everything is worded as tendencies for the reader to weigh
together with the chart-based result shown beside them."""
import grahabhava as G
from dashaphala import KN as PKN

T = G.T
T.update({
 "mind_care": ("ಮಾನಸಿಕ ಚಿಂತೆ — ಎಚ್ಚರ", "area needing care: mental worry"),
 "kin_care": ("ಬಂಧು-ಮಿತ್ರರ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: relatives and friends"),
 "arts": ("ಕಲೆ-ಸಂಗೀತದಲ್ಲಿ ಒಲವು", "inclined to arts and music"),
 "work_care": ("ಕಾರ್ಯದಲ್ಲಿ ವಿಘ್ನ — ಎಚ್ಚರ", "area needing care: obstacles in undertakings"),
})
_S = {"Su": "Sun", "Mo": "Moon", "Ma": "Mars", "Me": "Mercury", "Ju": "Jupiter", "Ve": "Venus", "Sa": "Saturn",
      "Ra": "Rahu", "Ke": "Ketu"}
# (dasha lord, bhukti lord, sloka, tags)
RAW = [
 ("Su", "Su", 62, "dhani mind_care wander"),
 ("Su", "Mo", 63, "dhani bandhu health_care"),
 ("Su", "Ma", 64, "dhani rajapriya sampat health_care"),
 ("Su", "Ra", 65, "kin_care shatru_care humiliation_care mind_care"),
 ("Su", "Ju", 66, "dhani dharmika punya sushila"),
 ("Su", "Sa", 67, "shatru_care idle_care mind_care humiliation_care"),
 ("Su", "Me", 68, "kin_care mind_care money_care comfort_care"),
 ("Su", "Ke", 69, "health_care mind_care"),
 ("Su", "Ve", 70, "dhani conduct_care idle_care"),
 ("Mo", "Mo", 74, "buddhi arts sukhi kirti tirtha property dhani authority_role"),
 ("Mo", "Ma", 75, "health_care humiliation_care money_care kin_care"),
 ("Mo", "Ra", 76, "shatru_care health_care kin_care money_care comfort_care"),
 ("Mo", "Ju", 77, "vahana sampat success"),
 ("Mo", "Sa", 78, "mother_care health_care kin_care mind_care"),
 ("Mo", "Me", 79, "dhani bandhu sampat"),
 ("Mo", "Ke", 80, "spouse_care kin_care health_care money_care"),
 ("Mo", "Ve", 81, "dhani sukhi agri health_care"),
 ("Mo", "Su", 82, "authority_role strong_body enemies_win"),
 ("Ma", "Ma", 85, "health_care kin_care sibling_care shatru_care work_care"),
 ("Ma", "Ra", 86, "shatru_care money_care"),
 ("Ma", "Ju", 87, "dhani property strong_body kirti sukhi"),
 ("Ma", "Sa", 88, "health_care shatru_care money_care"),
 ("Ma", "Me", 89, "dhani property mind_care shatru_care"),
 ("Ma", "Ke", 90, "health_care sibling_care kin_care shatru_care"),
 ("Ma", "Ve", 91, "dhani bandhu conduct_care"),
 ("Ma", "Su", 92, "kin_care mind_care health_care"),
 ("Ma", "Mo", 93, "sampat sensual"),
 ("Ra", "Ra", 97, "spouse_care judgement_care money_care wander mind_care"),
 ("Ra", "Ju", 98, "strong_body enemies_win rajapriya dhani child_sukha uddyami"),
 ("Ra", "Sa", 99, "health_care kin_care videsha"),
 ("Ra", "Me", 100, "bandhu dhani rajapriya child_sukha"),
 ("Ra", "Ke", 101, "shatru_care money_care humiliation_care child_care"),
 ("Ra", "Ve", 102, "vahana dhani videsha health_care shatru_care"),
 ("Ra", "Su", 103, "dani sukhi health_care"),
 ("Ra", "Mo", 104, "sukhi dhani agri bandhu"),
 ("Ra", "Ma", 105, "mind_care judgement_care work_care"),
 ("Ju", "Ju", 111, "rajapriya uddyami success buddhi"),
 ("Ju", "Sa", 112, "mind_care money_care child_care work_care kin_care"),
 ("Ju", "Me", 113, "dhani rajapriya sukhi sushila"),
 ("Ju", "Ke", 114, "tirtha dhani kin_care"),
 ("Ju", "Ve", 115, "vahana property rajapriya conduct_care humiliation_care"),
 ("Ju", "Su", 116, "enemies_win success uddyami dhani rajapriya strong_body"),
 ("Ju", "Mo", 117, "sampat rajapriya sukhi"),
 ("Ju", "Ma", 118, "work_care wander health_care money_care mind_care"),
 ("Ju", "Ra", 119, "health_care work_care money_care mind_care"),
 ("Sa", "Sa", 122, "health_care mind_care shatru_care money_care"),
 ("Sa", "Me", 124, "sukhi dhani kirti dharmika agri"),
 ("Sa", "Ke", 125, "health_care shatru_care mind_care"),
 ("Sa", "Ve", 126, "bandhu janapriya property dhani agri sukhi"),
 ("Sa", "Su", 127, "shatru_care mind_care"),
 ("Sa", "Mo", 128, "mind_care kin_care dhani health_care"),
 ("Sa", "Ma", 129, "health_care sibling_care mind_care humiliation_care"),
 ("Sa", "Ra", 130, "health_care shatru_care money_care"),
 ("Sa", "Ju", 131, "dharmika rajapriya sukhi authority_role"),
 ("Me", "Me", 134, "property dhani bandhu success"),
 ("Me", "Ke", 135, "kin_care mind_care comfort_care shatru_care work_care"),
 ("Me", "Ve", 136, "dharmika dani dhani sampat"),
 ("Me", "Su", 137, "sampat dhani rajapriya sukhi"),
 ("Me", "Mo", 138, "health_care shatru_care work_care"),
 ("Me", "Ma", 139, "enemies_win strong_body kirti dani rajapriya"),
 ("Me", "Ra", 140, "bandhu dhani sukhi buddhi rajapriya"),
 ("Me", "Ju", 141, "kin_care dhani child_sukha health_care"),
 ("Me", "Sa", 142, "dani dhani sampat money_care"),
 ("Ke", "Ke", 146, "comfort_care money_care shatru_care"),
 ("Ke", "Ve", 147, "spouse_care child_care kin_care health_care"),
 ("Ke", "Su", 148, "mind_care health_care videsha work_care"),
 ("Ke", "Mo", 149, "spouse_care child_care money_care mind_care"),
 ("Ke", "Ma", 150, "child_care spouse_care sibling_care health_care shatru_care kin_care"),
 ("Ke", "Ra", 151, "shatru_care mind_care kin_care"),
 ("Ke", "Ju", 152, "dharmika rajapriya strong_body child_sukha property"),
 ("Ke", "Sa", 153, "mind_care kin_care videsha"),
 ("Ke", "Me", 154, "bandhu dhani child_sukha buddhi"),
 ("Ve", "Ve", 159, "sampat kirti enemies_win sukhi"),
 ("Ve", "Su", 160, "health_care eye_care money_care shatru_care"),
 ("Ve", "Mo", 161, "health_care conduct_care comfort_care"),
 ("Ve", "Ma", 162, "health_care eye_care uddyami dhani property"),
 ("Ve", "Ra", 163, "money_care kin_care shatru_care health_care"),
 ("Ve", "Ju", 164, "dhani sampat dharmika spouse_care child_care"),
 ("Ve", "Sa", 165, "conduct_care property dhani enemies_win"),
 ("Ve", "Me", 166, "child_sukha bandhu dhani rajapriya sukhi strong_body"),
 ("Ve", "Ke", 167, "kin_care shatru_care money_care mind_care"),
]
assert len({(a, b) for a, b, _, _ in RAW}) == 81
TABLE = {(a, b): (sl, tg) for a, b, sl, tg in RAW}


def compute(lang="en"):
    """{dasha lord: {bhukti lord: {good, care, source}}} using planet keys such as "Sun"."""
    kn = lang == "kn"
    i = 0 if kn else 1
    out = {}
    for (a, b), (sl, tg) in TABLE.items():
        tl = tg.split()
        out.setdefault(_S[a], {})[_S[b]] = {
            "good": [T[t][i] for t in tl if not t.endswith("_care")],
            "care": [T[t][i] for t in tl if t.endswith("_care")],
            "source": f"{'ಜಾತಕ ಪಾರಿಜಾತ' if kn else 'Jataka Parijata'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XVIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}"}
    return out
