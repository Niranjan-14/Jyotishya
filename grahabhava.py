"""Results of the Sun, Moon, Mars, Mercury, Jupiter, Venus and Saturn placed in each house, from
Phaladeepika (Mantreswara; English translation by V. Subrahmanya Sastri, 2nd ed., 1950), Adhyaya VIII.
Verses about death, short life, a spouse's or children's death and similar are left out on purpose.
Sun in houses 1-7 (slokas 1-3, book pp.82-83) is read from the second scan (2015_92117); lines on short life, deformity and blindness are left out.
Rahu and Ketu in houses 1-12: slokas 25-33, book pp.94-97 (read from page images). Short life, death-like
and deformity lines are left out; results are worded as tendencies."""
from dashaphala import LORD, KN as PKN
import bhavesha as B

T = dict(B.T)
T.update({
 "kin_care": ("ಬಂಧು-ಮಿತ್ರರ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: relatives and friends"),
 "strong_body": ("ದೃಢ ಶರೀರ", "sturdy constitution"), "handsome": ("ಆಕರ್ಷಕ ರೂಪ", "pleasing appearance"),
 "fearless": ("ನಿರ್ಭಯ", "fearless"), "sweet_speech": ("ಮಧುರ ಮಾತು", "sweet speech"),
 "sensual": ("ಭೋಗ ಪ್ರವೃತ್ತಿ", "inclined to pleasures"), "harsh": ("ಕಠಿಣ ಸ್ವಭಾವ", "harsh nature"),
 "enemies_win": ("ವಿರೋಧಿಗಳ ಮೇಲೆ ಜಯ", "overcomes opponents"), "property": ("ಭೂಮಿ-ಮನೆ ಸುಖ", "comfort of land and home"),
 "mantra": ("ಮಂತ್ರ-ತಂತ್ರ ವಿದ್ಯೆ", "knowledge of mantras"), "agri": ("ಕೃಷಿಯಲ್ಲಿ ಒಲವು", "aptitude for agriculture"),
 "stubborn": ("ಹಠ ಸ್ವಭಾವ", "stubborn"), "wander": ("ಸಂಚಾರ ಪ್ರವೃತ್ತಿ", "wandering tendency"),
 "success": ("ಕಾರ್ಯಸಿದ್ಧಿ", "success in undertakings"), "later_gain": ("ಮುಂದಿನ ವಯಸ್ಸಿನಲ್ಲಿ ಸುಖ-ಸಂಪತ್ತು", "gains and comfort later in life"),
 "idle_care": ("ಜಡತ್ವ — ಎಚ್ಚರ", "area needing care: inaction"),
 "humiliation_care": ("ಅವಮಾನದ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "area needing care: loss of standing"),
 "hate_care": ("ಇತರರ ಅಸಹನೆ — ಎಚ್ಚರ", "area needing care: being disliked by others"),
 "father_care": ("ತಂದೆಯ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: father"),
 "eye_care": ("ಕಣ್ಣಿನ ಆರೋಗ್ಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: eyesight"),
 "waning_care": ("ಕ್ಷೀಣ ಚಂದ್ರ — ಲಗ್ನದ ಫಲ ಕಡಿಮೆ, ಆರೋಗ್ಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: waning Moon weakens these results"),
})
S = {"Sun": 0, "Moon": 1, "Mars": 2, "Mercury": 3, "Jupiter": 4, "Venus": 5, "Saturn": 6}
# (planet, houses, sloka, tags)
E = [
 ("Sun", (1,), 1, "harsh sahasi stubborn idle_care eye_care"),
 ("Sun", (2,), 2, "money_care speech_care judgement_care"),
 ("Sun", (3,), 2, "strong_body sahasi dhani dani kin_care"),
 ("Sun", (4,), 2, "comfort_care kin_care money_care"),
 ("Sun", (5,), 3, "comfort_care money_care child_care buddhi wander"),
 ("Sun", (6,), 3, "authority_role kirti guni dhani enemies_win"),
 ("Sun", (7,), 3, "humiliation_care wander spouse_care"),
 ("Sun", (8,), 3, "money_care eye_care"),
 ("Sun", (9,), 4, "child_sukha bandhu bhakta father_care"),
 ("Sun", (10,), 4, "child_sukha vahana buddhi dhani strong_body kirti authority_role"),
 ("Sun", (11,), 4, "dhani authority_role prasanna"),
 ("Sun", (12,), 4, "father_care eye_care money_care child_care"),
 ("Moon", (1,), 5, "strong_body fearless dhani"),
 ("Moon", (2,), 5, "dhani pandita sweet_speech sensual"),
 ("Moon", (3,), 5, "siblings sensual strong_body kripana"),
 ("Moon", (4,), 6, "sukhi sensual dani bandhu vahana kirti"),
 ("Moon", (5,), 6, "child_sukha buddhi advisor"),
 ("Moon", (6,), 6, "health_care humiliation_care"),
 ("Moon", (7,), 6, "handsome"),
 ("Moon", (8,), 7, "health_care"),
 ("Moon", (9,), 7, "bhagya dharmika child_sukha success"),
 ("Moon", (10,), 7, "dharmika dani"),
 ("Moon", (11,), 7, "mani dhani child_sukha bandhu"),
 ("Moon", (12,), 7, "hate_care humiliation_care idle_care"),
 ("Mars", (1,), 8, "harsh sahasi health_care"),
 ("Mars", (2,), 8, "dependence money_care"),
 ("Mars", (3,), 8, "guni dhani sahasi sukhi sibling_care"),
 ("Mars", (4,), 8, "comfort_care mother_care"),
 ("Mars", (5,), 9, "child_care comfort_care unsteady"),
 ("Mars", (6,), 9, "enemies_win dhani kirti authority_role sahasi"),
 ("Mars", (7,), 9, "conduct_care health_care spouse_care wander"),
 ("Mars", (8,), 9, "money_care health_care humiliation_care"),
 ("Mars", (9,), 10, "father_care conduct_care"),
 ("Mars", (10,), 10, "authority_role harsh dani kirti"),
 ("Mars", (11,), 10, "dhani sukhi sahasi prasanna sushila"),
 ("Mars", (12,), 10, "harsh spouse_care conduct_care eye_care"),
 ("Mercury", (1,), 11, "sweet_speech buddhi pandita"),
 ("Mercury", (2,), 11, "svarjita kavi sweet_speech bhogi"),
 ("Mercury", (3,), 11, "sahasi siblings comfort_care"),
 ("Mercury", (4,), 11, "pandita sukhi bandhu property dhani bhogi"),
 ("Mercury", (5,), 12, "pandita sukhi sahasi child_sukha mantra"),
 ("Mercury", (6,), 12, "krodhi nishthura enemies_win idle_care"),
 ("Mercury", (7,), 12, "pandita kirti"),
 ("Mercury", (8,), 12, "kirti kula authority_role"),
 ("Mercury", (9,), 13, "pandita dhani sushila dharmika gnani vakta"),
 ("Mercury", (10,), 13, "kushala pandita sahasi buddhi sukhi satya dharmika"),
 ("Mercury", (11,), 13, "satya dhani sukhi bandhu"),
 ("Mercury", (12,), 13, "comfort_care humiliation_care idle_care harsh"),
 ("Jupiter", (1,), 14, "handsome bhagya fearless child_sukha"),
 ("Jupiter", (2,), 14, "vakta pandita dhani handsome"),
 ("Jupiter", (3,), 14, "humiliation_care kripana siblings conduct_care"),
 ("Jupiter", (4,), 14, "sukhi mother bandhu child_sukha"),
 ("Jupiter", (5,), 15, "child_care buddhi advisor"),
 ("Jupiter", (6,), 15, "idle_care humiliation_care enemies_win mantra"),
 ("Jupiter", (7,), 15, "child_sukha prasanna dani"),
 ("Jupiter", (8,), 15, "money_care servitude conduct_care"),
 ("Jupiter", (9,), 16, "advisor dhani child_sukha dharmika kirti"),
 ("Jupiter", (10,), 16, "sushila kirti dhani rajapriya"),
 ("Jupiter", (11,), 16, "dhani fearless vahana"),
 ("Jupiter", (12,), 16, "hate_care nishthura child_care idle_care servitude"),
 ("Venus", (1,), 17, "strong_body handsome sukhi"),
 ("Venus", (2,), 17, "kavi dhani"),
 ("Venus", (3,), 17, "kripana comfort_care money_care hate_care spouse_care"),
 ("Venus", (4,), 17, "vahana property sukhi"),
 ("Venus", (5,), 18, "dhani dani buddhi child_sukha"),
 ("Venus", (6,), 18, "money_care comfort_care conduct_care"),
 ("Venus", (7,), 18, "conduct_care dhani"),
 ("Venus", (8,), 18, "dhani authority_role"),
 ("Venus", (9,), 19, "child_sukha bandhu rajapriya sampat"),
 ("Venus", (10,), 19, "kirti bandhu sukhi"),
 ("Venus", (11,), 19, "dhani sensual sampat"),
 ("Venus", (12,), 19, "sensual dhani"),
 ("Saturn", (2,), 21, "money_care later_gain videsha"),
 ("Saturn", (3,), 21, "buddhi dani sukhi idle_care"),
 ("Saturn", (4,), 22, "comfort_care mother_care health_care"),
 ("Saturn", (5,), 22, "child_care money_care unsteady comfort_care conduct_care"),
 ("Saturn", (6,), 22, "dhani mani shatru_care stubborn"),
 ("Saturn", (7,), 22, "spouse_care money_care wander"),
 ("Saturn", (8,), 23, "money_care health_care harsh"),
 ("Saturn", (9,), 24, "fortune_care father_care child_care money_care conduct_care"),
 ("Saturn", (10,), 24, "authority_role agri sahasi dhani kirti"),
 ("Saturn", (11,), 24, "dhani sahasi dhana_growth"),
 ("Saturn", (12,), 24, "money_care child_care health_care shatru_care"),
]
# Fallback only (Sun 1-7 now come from Phaladeepika above): earlier, when slokas 1-3 were missing, these came from
# Brihat Jataka (Varahamihira), Adhyaya XX, slokas 1-3 (book pp.378-380). Blindness and death lines are not used.
EB = [
 (1, 1, 378, "sahasi stubborn harsh eye_care"),
 (2, 1, 378, "dhani money_care health_care"),
 (3, 2, 379, "buddhi strong_body"),
 (4, 2, 379, "comfort_care"),
 (5, 2, 379, "child_care money_care"),
 (6, 2, 379, "strong_body enemies_win"),
 (7, 3, 380, "humiliation_care spouse_care"),
]
T["speech_care"] = ("ಮಾತಿನಲ್ಲಿ ಎಚ್ಚರ", "area needing care: speech")
# Rahu / Ketu: (planet, house, sloka, page, tags)
RK = [
 ("Rahu", 1, 25, 94, "dhani strong_body health_care"),
 ("Rahu", 2, 25, 94, "speech_care health_care dhani rajapriya krodhi"),
 ("Rahu", 3, 25, 94, "parakrami dhani sibling_care"),
 ("Rahu", 4, 25, 94, "judgement_care comfort_care bandhu"),
 ("Rahu", 5, 26, 94, "child_care nishthura health_care"),
 ("Rahu", 6, 26, 95, "shatru_care dhani health_care"),
 ("Rahu", 7, 26, 95, "money_care spouse_care conduct_care stubborn"),
 ("Rahu", 8, 26, 95, "conduct_care health_care money_care"),
 ("Rahu", 9, 27, 95, "nishthura authority_role dharma_care"),
 ("Rahu", 10, 27, 95, "kirti child_care dharma_care fearless"),
 ("Rahu", 11, 27, 95, "dhani child_care health_care"),
 ("Rahu", 12, 27, 95, "conduct_care money_care health_care"),
 ("Ketu", 1, 28, 96, "conduct_care humiliation_care"),
 ("Ketu", 2, 28, 96, "speech_care money_care judgement_care dependence"),
 ("Ketu", 3, 29, 96, "strong_body dhani kirti sukhi sibling_care"),
 ("Ketu", 4, 29, 96, "comfort_care mother_care videsha"),
 ("Ketu", 5, 30, 96, "child_care health_care conduct_care"),
 ("Ketu", 6, 30, 96, "guni kirti dhira authority_role enemies_win"),
 ("Ketu", 7, 31, 96, "humiliation_care conduct_care health_care spouse_care"),
 ("Ketu", 8, 31, 97, "relation_care health_care wishes_delayed"),
 ("Ketu", 9, 32, 97, "dharma_care father_care fortune_care money_care"),
 ("Ketu", 10, 32, 97, "dharma_care conduct_care sahasi kirti"),
 ("Ketu", 11, 33, 97, "dhani guni sukhi success"),
 ("Ketu", 12, 33, 97, "conduct_care money_care health_care"),
]
SATURN_1_OWN = ("authority_role", "kirti")          # sloka 20: own or exalted sign in lagna
SATURN_1_OTHER = ("comfort_care", "money_care", "idle_care")  # sloka 20: any other sign in lagna
SRC = "ಫಲದೀಪಿಕಾ", "Phaladeepika"


def compute(lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    sign = {p: int(l // 30) % 12 for p, l in lons.items()}
    out = []
    for pl in S:
        h = (sign[pl] - lagna) % 12 + 1
        row = next((r for r in rows if r["planet"] == pl), None)
        st = B._strength(rows, pl)
        tags = None
        sl = None
        if pl == "Saturn" and h == 1:
            sl = 20
            tags = SATURN_1_OWN if sign[pl] in (6, 9, 10) else SATURN_1_OTHER
        else:
            for p, hs, s, tg in E:
                if p == pl and h in hs:
                    tags, sl = tg.split(), s
                    break
        src = None
        if tags is None and pl == "Sun":
            for hh, sl_, pg, tg in EB:
                if hh == h:
                    tags, src = tg.split(), f"{'ಬೃಹಜ್ಜಾತಕ' if kn else 'Brihat Jataka'} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} XX, {'ಶ್ಲೋ' if kn else 'sl.'} {sl_}, {'ಪು.' if kn else 'p.'} {pg}"
                    break
        if tags is None:
            continue
        tags = list(tags)
        if pl == "Moon" and h == 1:
            waxing = ((lons["Moon"] - lons["Sun"]) % 360) < 180
            if not waxing:
                tags = ["waning_care"]
        i = 0 if kn else 1
        out.append({"planet": PKN[pl] if kn else pl, "key": pl, "house": h, "strength": st,
                    "good": [T[t][i] for t in tags if not t.endswith("_care")],
                    "care": [T[t][i] for t in tags if t.endswith("_care")],
                    "source": src or f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} VIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}"})
    for pl, hh, sl, pg, tg in RK:
        if (sign[pl] - lagna) % 12 + 1 != hh:
            continue
        i = 0 if kn else 1
        tl = tg.split()
        out.append({"planet": PKN[pl] if kn else pl, "key": pl, "house": hh, "strength": "na",
                    "good": [T[t][i] for t in tl if not t.endswith("_care")],
                    "care": [T[t][i] for t in tl if t.endswith("_care")],
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Adh.'} VIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
