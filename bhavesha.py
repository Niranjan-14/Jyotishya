"""Results of each house lord placed in each house, from Brihat Parashara Hora Shastra,
Bhavesha-phala adhyaya (Ganesh Dutt Pathak edition, printed pp.185-197, verses 1-91).
Only the parts that can be stated as a character or life-area tendency are used. Verses about death,
illegitimacy, spouse's death, fidelity and timing of events are left out on purpose.
Verse 92-94: the results come in full from a strong planet, half from a medium one, a quarter from a weak one.
Strength here comes from the Shadbala ratio already computed for the chart (>=1 strong, 0.75-1 medium, below weak)."""
from dashaphala import LORD, KN as PKN

T = {  # tag: (Kannada, English)
 "sukhi": ("ಸುಖಿ", "comfortable and content"), "parakrami": ("ಪರಾಕ್ರಮಿ", "courageous and capable"),
 "manasvi": ("ಮನಸ್ವಿ", "strong-minded"), "chanchala": ("ಚಂಚಲ ಸ್ವಭಾವ", "restless by nature"),
 "dhani": ("ಧನವಂತ", "tendency to wealth"), "pandita": ("ವಿದ್ಯಾವಂತ", "learned"),
 "sushila": ("ಸುಶೀಲ", "of good character"), "dharmika": ("ಧರ್ಮನಿಷ್ಠ", "inclined to dharma"),
 "gnani": ("ಜ್ಞಾನಿ", "wise"), "mani": ("ಮಾನಿ", "self-respecting"), "buddhi": ("ಬುದ್ಧಿವಂತ", "intelligent"),
 "kirti": ("ಕೀರ್ತಿವಂತ", "renowned"), "sampat": ("ಸರ್ವಸಂಪತ್ತು", "all-round prosperity"),
 "parent": ("ಮಾತಾಪಿತೃ ಸುಖ", "comfort from parents"), "siblings": ("ಸಹೋದರ ಬಲ", "support of siblings"),
 "dani": ("ದಾನಶೀಲ", "generous"), "krodhi": ("ಕೋಪ ಹೆಚ್ಚು", "tendency to anger"),
 "lobhi": ("ಲೋಭ ಪ್ರವೃತ್ತಿ", "tendency to greed"), "rajapriya": ("ಅಧಿಕಾರಿಗಳ ಮನ್ನಣೆ", "favour of those in authority"),
 "bhagya": ("ಭಾಗ್ಯವಂತ", "fortunate"), "janapriya": ("ಜನಪ್ರಿಯ", "popular"), "bhakta": ("ದೈವಭಕ್ತಿ", "devout"),
 "vakta": ("ವಾಗ್ಮಿ", "eloquent"), "kavi": ("ಕಾವ್ಯ ಶಕ್ತಿ", "poetic ability"), "uddyami": ("ಉದ್ಯಮಶೀಲ", "enterprising"),
 "svarjita": ("ಸ್ವಪರಿಶ್ರಮದ ಸಂಪಾದನೆ", "earns by own effort"), "satya": ("ಸತ್ಯವಾದಿ", "truthful"),
 "tirtha": ("ತೀರ್ಥಯಾತ್ರೆಯಲ್ಲಿ ಆಸಕ್ತಿ", "drawn to pilgrimage"), "kushala": ("ಕಾರ್ಯಕುಶಲ", "skilled in work"),
 "videsha": ("ಮನೆಯಿಂದ ದೂರ ವಾಸ", "tends to live away from home"), "aloof": ("ವೈರಾಗ್ಯ ಪ್ರವೃತ್ತಿ", "detached outlook"),
 "guni": ("ಗುಣವಂತ", "of good qualities"), "bhogi": ("ಭೋಗಿ", "enjoys comforts"), "sahasi": ("ಸಾಹಸಿ", "bold"),
 "prasanna": ("ಪ್ರಸನ್ನಚಿತ್ತ", "cheerful"), "nishthura": ("ನಿಷ್ಠುರ ಸ್ವಭಾವ", "blunt by nature"),
 "kripana": ("ಜಿಪುಣತನ", "frugal to a fault"), "sukhi_later": ("ಜೀವನದ ಉತ್ತರಾರ್ಧದಲ್ಲಿ ಸುಖ", "greater comfort in later life"),
 "vaidya": ("ವೈದ್ಯ/ಚಿಕಿತ್ಸಾ ವೃತ್ತಿಯಲ್ಲಿ ಒಲವು", "aptitude for healing work"),
 "hidden_gain": ("ಗುಪ್ತ/ಅನಿರೀಕ್ಷಿತ ಧನಲಾಭ", "gain from hidden or unexpected sources"),
 "authority_job": ("ಅಧಿಕಾರ ಸಂಬಂಧಿತ ವೃತ್ತಿ", "livelihood linked to authority"),
 "dhana_shatru": ("ಪ್ರತಿಸ್ಪರ್ಧಿಗಳಿಂದ ಧನಲಾಭ", "gain through rivals or competition"),
 "child_sukha": ("ಸಂತಾನ ಸುಖ", "comfort from children"), "mother": ("ತಾಯಿಯ ಸುಖ", "comfort from mother"),
 "advisor": ("ಸಲಹೆಗಾರ/ಮಾರ್ಗದರ್ಶಕ ಸ್ಥಾನ", "role as adviser or guide"),
 "child_success": ("ಮಕ್ಕಳಿಗೆ ಉನ್ನತ ಸ್ಥಾನ", "children rise to standing"),
 "author": ("ಗ್ರಂಥ ರಚನೆ ಶಕ್ತಿ", "ability in writing"), "rasayana": ("ರಸಾಯನ ವಿದ್ಯೆಯಲ್ಲಿ ಪರಿಣತಿ", "skill in chemistry or processes"),
 "vidya_many": ("ಹಲವು ವಿದ್ಯೆಗಳಲ್ಲಿ ಪರಿಣತಿ", "skill in many fields of learning"),
 "speech_hesitant": ("ಸಭೆಯಲ್ಲಿ ಮಾತನಾಡಲು ಸಂಕೋಚ", "hesitant in speaking before assemblies"),
 "parent_fame": ("ತಂದೆಯ ಹೆಸರಿನಿಂದ ಖ್ಯಾತಿ", "fame through the father's name"),
 "fortune_spouse": ("ವಿವಾಹದ ನಂತರ ಭಾಗ್ಯೋದಯ", "rise in fortune through marriage"),
 "wishes_delayed": ("ಬಯಸಿದ ಕಾರ್ಯ ಸುಲಭವಾಗಿ ಸಿದ್ಧಿಸದು", "wishes are not easily fulfilled"),
 "authority_role": ("ಮಂತ್ರಿ/ನಾಯಕ ಸ್ಥಾನದ ಪ್ರವೃತ್ತಿ", "tendency towards a leading or ministerial role"),
 "punya": ("ಪುಣ್ಯವಂತ", "meritorious"), "dhira": ("ಧೀರ", "steady"), "guru_bhakti": ("ಗುರುಭಕ್ತಿ", "reverence for teachers"),
 "dhana_growth": ("ಧನ ವೃದ್ಧಿ", "steady growth of wealth"), "kula": ("ಕುಲ ಪಾಲಕ", "upholds the family"),
 "bandhu": ("ಬಂಧು-ಮಿತ್ರರ ಸಹಕಾರ", "support of kin and friends"),
 "sattvika": ("ಸಾತ್ವಿಕ", "sattvic temperament"), "samadrishti": ("ಸಮದೃಷ್ಟಿ", "even-minded"),
 "kula_khyati": ("ಕುಲದಲ್ಲಿ ಖ್ಯಾತಿ", "renowned in the family"),
 "fluctuating": ("ಆದಾಯ ಏರಿಳಿತ", "income and means fluctuate"), "unsteady": ("ಅಸ್ಥಿರ ಚಿತ್ತ", "unsteady mind"),
 "vahana": ("ವಾಹನ ಸುಖ", "comfort of vehicles"), "kin_rivalry": ("ಸ್ವಜಾತಿಯವರಿಂದ ಪೈಪೋಟಿ", "rivalry from own community"),
 "dependence": ("ಇತರರ ಸಂಪನ್ಮೂಲದ ಮೇಲೆ ಅವಲಂಬನೆ", "relies on others' resources"),
 "servitude": ("ಇತರರ ಸೇವೆ/ಅಧೀನ ಕೆಲಸ", "work under others"),
 "family_care": ("ಬಂಧುಗಳೊಂದಿಗೆ ಮನಸ್ತಾಪದ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "care: friction with relatives"),
 "health_care": ("ಆರೋಗ್ಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: health"),
 "money_care": ("ಹಣಕಾಸಿನಲ್ಲಿ ಎಚ್ಚರ", "area needing care: finances"),
 "child_care": ("ಸಂತಾನ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: matters of children"),
 "spouse_care": ("ದಾಂಪತ್ಯ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: married life"),
 "conduct_care": ("ನಡತೆ-ಸಂಯಮದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: conduct and restraint"),
 "comfort_care": ("ಸುಖ-ಸೌಕರ್ಯದಲ್ಲಿ ಕೊರತೆಯ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "area needing care: personal comfort"),
 "parent_care": ("ಪೋಷಕರ ಸುಖದಲ್ಲಿ ಕೊರತೆಯ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "area needing care: comfort from parents"),
 "sibling_care": ("ಸಹೋದರರ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: siblings"),
 "shatru_care": ("ವಿರೋಧಿಗಳಿಂದ ತೊಂದರೆಯ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "area needing care: opponents"),
 "judgement_care": ("ನಿರ್ಣಯಗಳಲ್ಲಿ ಎಚ್ಚರ", "area needing care: judgement"),
 "dharma_care": ("ಧರ್ಮ-ಆಚಾರದಲ್ಲಿ ಎಚ್ಚರ", "area needing care: dharma and observance"),
 "fortune_care": ("ಭಾಗ್ಯದಲ್ಲಿ ಅಡೆತಡೆ — ಎಚ್ಚರ", "area needing care: fortune comes with delay"),
 "mother_care": ("ತಾಯಿಯ ಸುಖದಲ್ಲಿ ಕೊರತೆಯ ಸಾಧ್ಯತೆ — ಎಚ್ಚರ", "area needing care: comfort from mother"),
 "childhood_care": ("ಬಾಲ್ಯದಲ್ಲಿ ಕಷ್ಟದ ಸಾಧ್ಯತೆ", "a harder childhood is indicated"),
 "relation_care": ("ಸ್ನೇಹ-ಗುರು ಸಂಬಂಧಗಳಲ್ಲಿ ಎಚ್ಚರ", "area needing care: friendships and teachers"),
 "selffocus": ("ತನ್ನ ಪೋಷಣೆಗೆ ಹೆಚ್ಚು ಗಮನ", "attentive to own wellbeing"),
}
# (lord of house, houses it is placed in, verse, tags)
E = [
 (1, (1,), 1, "sukhi parakrami manasvi chanchala"),
 (1, (2, 11), 2, "dhani pandita sushila dharmika gnani"),
 (1, (3, 6), 3, "parakrami sampat mani buddhi sukhi"),
 (1, (10, 4), 4, "parent siblings guni"),
 (1, (5,), 5, "dani krodhi lobhi rajapriya child_care"),
 (1, (7,), 6, "aloof videsha spouse_care"),
 (1, (12, 8), 7, "pandita krodhi conduct_care"),
 (1, (9,), 8, "bhagya janapriya bhakta pandita vakta"),
 (2, (1,), 9, "dhani nishthura family_care"),
 (2, (2,), 10, "dhani dharmika child_care"),
 (2, (3, 4), 11, "parakrami buddhi guni lobhi"),
 (2, (5,), 12, "dhani kripana kirti"),
 (2, (6,), 13, "dhana_shatru money_care"),
 (2, (7,), 14, "vaidya conduct_care spouse_care"),
 (2, (8,), 15, "hidden_gain spouse_care"),
 (2, (9, 11), 16, "dhani uddyami pandita childhood_care sukhi_later"),
 (2, (10,), 17, "mani pandita dhani child_care"),
 (2, (12,), 18, "gnani sahasi money_care authority_job"),
 (3, (1, 11), 19, "svarjita sahasi servitude health_care"),
 (3, (2,), 20, "dependence comfort_care"),
 (3, (3,), 21, "parakrami dhani prasanna sukhi"),
 (3, (4, 10, 5), 22, "sukhi dhani buddhi"),
 (3, (6,), 23, "sibling_care"),
 (3, (7, 8), 24, "conduct_care childhood_care"),
 (3, (12, 9), 25, "fortune_spouse"),
 (4, (1,), 26, "parent_fame"),
 (4, (2,), 27, "sampat mani sahasi bhogi"),
 (4, (3, 11), 28, "health_care dani guni svarjita"),
 (4, (4,), 29, "sampat kushala sushila mani dhani sukhi"),
 (4, (5, 9), 30, "sukhi janapriya bhakta mani svarjita"),
 (4, (6,), 31, "videsha krodhi conduct_care"),
 (4, (7,), 32, "vidya_many speech_hesitant"),
 (4, (12, 8), 33, "comfort_care parent_care"),
 (4, (10,), 34, "rajapriya rasayana sukhi prasanna"),
 (5, (1, 3), 35, "kripana"),
 (5, (8, 2), 36, "child_sukha health_care krodhi dhani"),
 (5, (4,), 37, "mother dhani buddhi advisor"),
 (5, (5,), 38, "child_care"),
 (5, (6, 12), 39, "child_care"),
 (5, (7,), 40, "mani dharmika bhakta"),
 (5, (9, 10), 41, "child_success"),
 (5, (11,), 42, "pandita janapriya author kushala child_sukha dhani"),
 (6, (7, 11, 1), 43, "kirti dhani guni mani sahasi child_care"),
 (6, (10, 2), 44, "sahasi kula_khyati videsha vakta kushala"),
 (6, (3, 4), 45, "manasvi kripana unsteady dhani"),
 (6, (5,), 46, "fluctuating sukhi kushala"),
 (6, (6,), 47, "kin_rivalry vahana"),
 (6, (8, 12), 48, "health_care conduct_care"),
 (6, (9,), 49, "fluctuating"),
 (7, (1, 7), 50, "pandita conduct_care health_care"),
 (7, (3, 11), 52, "child_care"),
 (7, (5,), 54, "guni mani dhani prasanna"),
 (7, (6, 8), 55, "spouse_care krodhi comfort_care"),
 (7, (12,), 56, "money_care kripana"),
 (8, (1, 7), 57, "health_care spouse_care"),
 (8, (2,), 58, "money_care"),
 (8, (3,), 59, "sibling_care health_care"),
 (8, (4,), 60, "comfort_care parent_care"),
 (8, (5, 11), 61, "judgement_care"),
 (8, (6, 12), 62, "health_care"),
 (8, (8,), 63, "conduct_care"),
 (8, (9,), 64, "conduct_care dharma_care"),
 (8, (10,), 65, "servitude mother_care"),
 (9, (1, 7), 66, "guni kirti wishes_delayed"),
 (9, (3, 2), 67, "bhagya dhani guni pandita janapriya"),
 (9, (10, 4), 68, "authority_role punya kirti buddhi sahasi"),
 (9, (5, 11), 69, "bhagya janapriya guru_bhakti mani dhira"),
 (9, (6, 8, 12), 70, "fortune_care mother_care sibling_care"),
 (10, (1,), 71, "kavi childhood_care sukhi_later dhana_growth"),
 (10, (2, 3, 7), 72, "manasvi guni buddhi satya"),
 (10, (4, 10), 73, "gnani sukhi parakrami bhakta dharmika satya"),
 (10, (5, 11), 74, "dhani child_sukha prasanna satya sukhi"),
 (10, (6, 12), 75, "shatru_care kushala comfort_care"),
 (10, (8,), 76, "conduct_care mother_care"),
 (10, (9,), 77, "kula bandhu siblings"),
 (11, (1,), 78, "dhani sattvika samadrishti vakta"),
 (11, (2, 5), 79, "sukhi child_sukha dharmika sampat"),
 (11, (3, 4), 80, "tirtha kushala health_care"),
 (11, (6,), 81, "health_care videsha servitude"),
 (11, (7, 8), 82, "guni dani spouse_care"),
 (11, (10, 9), 83, "rajapriya dhani kushala satya dharmika"),
 (11, (11,), 84, "buddhi pandita kavi"),
 (11, (12,), 85, "conduct_care"),
 (12, (7, 1), 86, "spouse_care health_care money_care"),
 (12, (2, 8), 87, "bhakta dharmika guni"),
 (12, (3, 9), 88, "selffocus relation_care"),
 (12, (5, 4), 89, "child_care comfort_care tirtha kripana health_care"),
 (12, (6, 12), 90, "conduct_care krodhi child_care"),
 (12, (10, 11), 91, "child_care comfort_care"),
]
PAGE = [(1, 8, 185), (9, 15, 186), (16, 22, 187), (23, 28, 188), (29, 34, 189), (35, 42, 190), (43, 49, 191),
        (50, 56, 192), (57, 62, 193), (63, 70, 194), (71, 77, 195), (78, 85, 196), (86, 91, 197)]
# NOTE printed page = pdf page + 2; verse ranges were read from pdf pages 183-195.
ORD = {1: "1st", 2: "2nd", 3: "3rd"}


def _page(v):
    for a, b, p in PAGE:
        if a <= v <= b:
            return p
    return 185


def _strength(rows, planet):
    for r in rows:
        if r["planet"] == planet:
            x = r["ratio"]
            return "strong" if x >= 1 else ("medium" if x >= 0.75 else "weak")
    return "medium"


def compute(lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    sign = {p: int(l // 30) % 12 for p, l in lons.items()}
    out = []
    for h in range(1, 13):
        lord = LORD[(lagna + h - 1) % 12]
        if lord not in sign:
            continue
        where = (sign[lord] - lagna) % 12 + 1
        for lh, houses, verse, tags in E:
            if lh == h and where in houses:
                st = _strength(rows, lord)
                tl = tags.split()
                good = [T[t][0 if kn else 1] for t in tl if not t.endswith("_care")]
                care = [T[t][0 if kn else 1] for t in tl if t.endswith("_care")]
                out.append({"house": h, "lord": PKN[lord] if kn else lord, "in_house": where, "strength": st,
                            "good": good, "care": care,
                            "source": f"{'ಬೃಹತ್ ಪರಾಶರ ಹೋರಾಶಾಸ್ತ್ರ' if kn else 'Brihat Parashara Hora Shastra'} p.{_page(verse)}, {'ಶ್ಲೋ' if kn else 'v.'} {verse}"})
                break
    return out
