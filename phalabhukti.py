"""Results of each dasha-and-bhukti (81 pairs, Vimshottari) from Phaladeepika (Mantreswara; V. Subrahmanya Sastri's
English translation, 1950), Adhyaya XXI "Antardasha" slokas 3-83.  The book states them without conditions on the chart
(only a few add "if the planet is malefic"), so they do not depend on the chart.  Lines about death are left out on
purpose; everything is worded as tendencies, with the Jataka Parijata result shown beside it."""
import dashabhukti as D

T = D.T
_S = D._S
SRC = ("ಫಲದೀಪಿಕಾ", "Phaladeepika")
RAW = [
 ("Su", "Su", 3, "rajapriya kirti wander dhani health_care father_care"),
 ("Su", "Mo", 4, "enemies_win dhani agri bandhu"),
 ("Su", "Ma", 5, "health_care humiliation_care shatru_care kin_care money_care"),
 ("Su", "Ra", 6, "shatru_care money_care sensual health_care eye_care"),
 ("Su", "Ju", 7, "enemies_win dhani dharmika health_care"),
 ("Su", "Sa", 8, "money_care child_care parent_care comfort_care health_care"),
 ("Su", "Me", 9, "health_care money_care"),
 ("Su", "Ke", 10, "kin_care shatru_care money_care humiliation_care health_care"),
 ("Su", "Ve", 11, "health_care money_care child_care spouse_care"),
 ("Mo", "Mo", 12, "sukhi mother sensual child_sukha"),
 ("Mo", "Ma", 13, "health_care mind_care shatru_care money_care"),
 ("Mo", "Ra", 14, "humiliation_care shatru_care kin_care health_care"),
 ("Mo", "Ju", 15, "dani sukhi bandhu rajapriya"),
 ("Mo", "Sa", 16, "health_care kin_care child_care spouse_care"),
 ("Mo", "Me", 17, "dhani vahana sukhi buddhi"),
 ("Mo", "Ke", 18, "mind_care money_care kin_care"),
 ("Mo", "Ve", 19, "dhani property child_sukha agri vahana"),
 ("Mo", "Su", 20, "rajapriya parakrami enemies_win health_care"),
 ("Ma", "Ma", 21, "health_care sibling_care shatru_care kin_care"),
 ("Ma", "Ra", 22, "shatru_care health_care eye_care kin_care"),
 ("Ma", "Ju", 23, "dharmika tirtha punya child_sukha bandhu health_care"),
 ("Ma", "Sa", 24, "child_care spouse_care money_care health_care mind_care"),
 ("Ma", "Me", 25, "shatru_care money_care"),
 ("Ma", "Ke", 26, "money_care videsha work_care"),
 ("Ma", "Ve", 27, "shatru_care videsha money_care eye_care"),
 ("Ma", "Su", 28, "rajapriya kirti parakrami dhani"),
 ("Ma", "Mo", 29, "dhani child_sukha enemies_win health_care parent_care"),
 ("Ra", "Ra", 30, "health_care mind_care conduct_care kin_care"),
 ("Ra", "Ju", 31, "sukhi dharmika buddhi"),
 ("Ra", "Sa", 32, "health_care child_care spouse_care sibling_care money_care"),
 ("Ra", "Me", 33, "child_sukha dhani bandhu buddhi"),
 ("Ra", "Ke", 34, "health_care shatru_care kin_care"),
 ("Ra", "Ve", 35, "sensual vahana property relation_care"),
 ("Ra", "Su", 36, "shatru_care eye_care health_care child_care spouse_care"),
 ("Ra", "Mo", 37, "spouse_care mind_care money_care child_care"),
 ("Ra", "Ma", 38, "shatru_care health_care eye_care work_care"),
 ("Ju", "Ju", 39, "sampat kirti rajapriya child_sukha"),
 ("Ju", "Sa", 40, "conduct_care money_care health_care"),
 ("Ju", "Me", 41, "conduct_care health_care"),
 ("Ju", "Ke", 42, "health_care mind_care spouse_care child_care"),
 ("Ju", "Ve", 43, "dhani child_sukha sensual dharmika"),
 ("Ju", "Su", 44, "success rajapriya kirti vahana"),
 ("Ju", "Mo", 45, "sensual enemies_win dhani agri kirti dharmika"),
 ("Ju", "Ma", 46, "bandhu dhani property parakrami eye_care"),
 ("Ju", "Ra", 47, "kin_care mind_care health_care shatru_care money_care"),
 ("Sa", "Sa", 48, "agri dhani health_care idle_care conduct_care"),
 ("Sa", "Me", 49, "sampat sukhi rajapriya bandhu health_care sibling_care child_care"),
 ("Sa", "Ke", 50, "health_care shatru_care family_care spouse_care"),
 ("Sa", "Ve", 51, "bandhu sukhi agri dhani videsha"),
 ("Sa", "Su", 52, "shatru_care kin_care health_care money_care eye_care"),
 ("Sa", "Mo", 53, "spouse_care health_care kin_care"),
 ("Sa", "Ma", 54, "work_care kin_care health_care shatru_care eye_care"),
 ("Sa", "Ra", 55, "conduct_care health_care"),
 ("Sa", "Ju", 56, "dharmika sukhi dhani child_sukha"),
 ("Me", "Me", 57, "dharmika pandita kirti dhani sukhi"),
 ("Me", "Ke", 58, "mind_care kin_care money_care comfort_care"),
 ("Me", "Ve", 59, "dharmika dani bandhu sampat"),
 ("Me", "Su", 60, "dhani vahana rajapriya"),
 ("Me", "Mo", 61, "health_care eye_care"),
 ("Me", "Ma", 62, "health_care eye_care shatru_care money_care humiliation_care"),
 ("Me", "Ra", 63, "humiliation_care money_care health_care eye_care"),
 ("Me", "Ju", 64, "strong_body enemies_win fearless dharmika rajapriya"),
 ("Me", "Sa", 65, "money_care work_care health_care dharma_care"),
 ("Ke", "Ke", 66, "shatru_care kin_care health_care money_care speech_care"),
 ("Ke", "Ve", 67, "kin_care spouse_care humiliation_care"),
 ("Ke", "Su", 68, "health_care kin_care videsha dhani"),
 ("Ke", "Mo", 69, "money_care child_care"),
 ("Ke", "Ma", 70, "kin_care shatru_care family_care"),
 ("Ke", "Ra", 71, "shatru_care mind_care humiliation_care"),
 ("Ke", "Ju", 72, "child_sukha dharmika dhani property rajapriya"),
 ("Ke", "Sa", 73, "work_care money_care shatru_care humiliation_care"),
 ("Ke", "Me", 74, "child_sukha rajapriya property money_care agri"),
 ("Ve", "Ve", 75, "sensual vahana dhani rajapriya"),
 ("Ve", "Su", 76, "health_care eye_care kin_care humiliation_care"),
 ("Ve", "Mo", 77, "health_care money_care"),
 ("Ve", "Ma", 78, "health_care property dhani conduct_care work_care"),
 ("Ve", "Ra", 79, "dhani child_sukha rajapriya bandhu shatru_care"),
 ("Ve", "Ju", 80, "dharmika sukhi authority_role"),
 ("Ve", "Sa", 81, "rajapriya dhani sampat"),
 ("Ve", "Me", 82, "child_sukha sukhi kirti enemies_win health_care"),
 ("Ve", "Ke", 83, "child_care comfort_care health_care conduct_care"),
]
assert len({(a, b) for a, b, _, _ in RAW}) == 81
for _a, _b, _s, tg in RAW:
    for t in tg.split():
        assert t in T, t
PAGE = {3: 222, 4: 222, 5: 222, 6: 223, 7: 223, 8: 223, 9: 223, 10: 224, 11: 224, 12: 224, 13: 224, 14: 225, 15: 225, 16: 225,
        17: 225, 18: 226, 19: 226, 20: 226, 21: 226, 22: 227, 23: 227, 24: 228, 25: 228, 26: 228, 27: 228, 28: 229, 29: 229,
        30: 229, 31: 230, 32: 230, 33: 230, 34: 230, 35: 231, 36: 231, 37: 231, 38: 231, 39: 232, 40: 232, 41: 232, 42: 232,
        43: 233, 44: 233, 45: 233, 46: 234, 47: 234, 48: 234, 49: 235, 50: 235, 51: 235, 52: 235, 53: 236, 54: 236, 55: 236,
        56: 237, 57: 237, 58: 237, 59: 237, 60: 237, 61: 237, 62: 237, 63: 238, 64: 238, 65: 238, 66: 238, 67: 239, 68: 239,
        69: 239, 70: 239, 71: 240, 72: 240, 73: 240, 74: 240, 75: 240, 76: 241, 77: 241, 78: 241, 79: 241, 80: 242, 81: 242,
        82: 242, 83: 242}


def compute(lang="en"):
    """{dasha lord: {bhukti lord: {good, care, source}}} with planet keys such as "Sun"."""
    kn = lang == "kn"
    i = 0 if kn else 1
    out = {}
    for a, b, sl, tg in RAW:
        tl = tg.split()
        out.setdefault(_S[a], {})[_S[b]] = {
            "good": [T[t][i] for t in tl if not t.endswith("_care")],
            "care": [T[t][i] for t in tl if t.endswith("_care")],
            "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XXI, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {PAGE[sl]}"}
    return out
