"""Life-area readings for each planet's dasha, built from the rules of Phaladeepika (Mantreswara).

Source: Phaladeepika, V. Subrahmanya Sastri translation (1950).
  ch.19  results of each planet's dasha (sl. 5-26)
  ch.20  results of the dasha of the lord of each house 1..12, when strong (sl. 2-13) and
         when weak (sl. 15-20); sl. 14 says which placements count as strong or weak.
The wording is our own paraphrase.  Statements about death, which the book makes in a few weak-lord
verses, are deliberately softened to "worry / difficulty": the app shows tendencies, not events.
Every line carries its verse number so a purohit can check it against the book.
"""
from dashaphala import PLANETS, KN, LORD, _dignity, COMBUST

NAME = "ಫಲದೀಪಿಕಾ" , "Phaladeepika"

AREA = {  # house -> (kn, en)
    1: ("ವ್ಯಕ್ತಿತ್ವ ಮತ್ತು ದೇಹಬಲ", "Self and vitality"), 2: ("ಕುಟುಂಬ ಮತ್ತು ಧನ", "Family and wealth"),
    3: ("ಸಹೋದರ ಮತ್ತು ಪ್ರಯತ್ನ", "Siblings and effort"), 4: ("ಮನೆ, ತಾಯಿ, ವಾಹನ", "Home, mother, vehicles"),
    5: ("ಸಂತಾನ ಮತ್ತು ವಿದ್ಯೆ", "Children and learning"), 6: ("ಶತ್ರು, ಸೇವೆ, ಸಾಲ", "Rivals, service, debts"),
    7: ("ದಾಂಪತ್ಯ ಮತ್ತು ಸಂಗಾತಿ", "Marriage and partnership"), 8: ("ಅಡೆತಡೆ ಮತ್ತು ಪರಿವರ್ತನೆ", "Obstacles and upheaval"),
    9: ("ಭಾಗ್ಯ ಮತ್ತು ಧರ್ಮ", "Fortune and dharma"), 10: ("ವೃತ್ತಿ ಮತ್ತು ಕೀರ್ತಿ", "Career and standing"),
    11: ("ಲಾಭ ಮತ್ತು ಬಂಧುಗಳು", "Gains and relatives"), 12: ("ವ್ಯಯ ಮತ್ತು ಪರದೇಶ", "Expenses and foreign lands"),
}
# house -> (strong text kn/en, verse), (weak text kn/en, verse)
STRONG = {
    1: ("ಸ್ಥಾನಮಾನದ ಏರಿಕೆ, ಸುಖ, ದೇಹಬಲ, ಬೆಳೆಯುವ ಸಮೃದ್ಧಿ", "Rise in standing, comfort, bodily vigour, growing prosperity", 2),
    2: ("ಕುಟುಂಬಕ್ಕೆ ಲಾಭ, ಉತ್ತಮ ಭೋಜನ, ಮಾತು ಅಥವಾ ಬೋಧನೆಯಿಂದ ಆದಾಯ, ಸಭೆಯಲ್ಲಿ ಮನ್ನಣೆ",
        "Gain for the family, good food, income through speech or teaching, respect in gatherings", 3),
    3: ("ಸಹೋದರರ ಮತ್ತು ಇತರರ ಸಹಾಯ, ಧೈರ್ಯ ತೋರುವ ಅವಕಾಶ, ಗುಣಗಳಿಗೆ ಪ್ರಶಂಸೆ",
        "Help from siblings and others, chances to show courage, praise for one's qualities", 4),
    4: ("ಬಂಧುಗಳ ಸಹಾಯ, ಕೃಷಿಯಲ್ಲಿ ಯಶಸ್ಸು, ವಾಹನ, ಹೊಸ ಭೂಮಿ ಅಥವಾ ಮನೆ, ಧನ, ಪದೋನ್ನತಿ",
        "Help of relatives, success in farming, vehicles, new land or house, wealth, promotion", 5),
    5: ("ಸಂತಾನ ಪ್ರಾಪ್ತಿ, ಬಂಧುಗಳಲ್ಲಿ ಸಂತೋಷ, ಸಲಹೆ ಅಥವಾ ಅಧಿಕಾರದ ಸ್ಥಾನ, ಪುಣ್ಯಕಾರ್ಯ",
        "Child-related blessings, cheer among relatives, a position of counsel or authority, meritorious deeds", 6),
    6: ("ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಆರೋಗ್ಯ, ಉದಾರತೆ, ನಿರ್ಭಯ, ಸಮೃದ್ಧಿ",
        "Victory over rivals, good health, generosity, fearlessness, prosperity", 7),
    7: ("ಹೊಸ ವಸ್ತ್ರ ಮತ್ತು ಆಭರಣ, ದಾಂಪತ್ಯ ಸುಖ, ಶುಭಕಾರ್ಯ, ಸಂತೋಷದ ಪ್ರಯಾಣ",
        "New clothes and ornaments, marital contentment, auspicious functions, pleasant trips", 8),
    8: ("ಸಾಲ ನಿವಾರಣೆ, ಸ್ಥಾನ ಏರಿಕೆ, ಕಲಹ ಶಾಂತಿ, ಪಶು ಮತ್ತು ಸೇವಕರ ಲಾಭ (ಬಲವಿದ್ದಾಗ ಮಾತ್ರ)",
        "Debts cleared, rise in status, quarrels end, gain of cattle and helpers (only when strong)", 9),
    9: ("ಕುಟುಂಬದೊಂದಿಗೆ ಸ್ಥಿರ ಸಮೃದ್ಧಿ, ಸತ್ಕಾರ್ಯ, ಅಧಿಕಾರಿಗಳ ಅನುಗ್ರಹ, ದೇವ-ಬ್ರಾಹ್ಮಣ ಸೇವೆಯ ಅವಕಾಶ",
        "Steady prosperity with family, good deeds, favour of authority, chances to honour elders and deities", 10),
    10: ("ಆರಂಭಿಸಿದ ಕಾರ್ಯ ಪೂರ್ಣ, ಯಶಸ್ಸು, ಕೀರ್ತಿ, ಸಾಮಾಜಿಕ ಸ್ಥಾನ ಏರಿಕೆ",
         "Ventures reach completion, success, fame, rise in social standing", 11),
    11: ("ಸ್ಥಿರ ಲಾಭ, ಬಂಧುಗಳ ಸಮಾಗಮ, ಗೃಹ ಸುಖ", "Steady gains, reunion with relatives, domestic happiness", 12),
    12: ("ಸತ್ಕಾರ್ಯಕ್ಕೆ ವ್ಯಯ, ಪುಣ್ಯದಿಂದ ದೋಷ ಪರಿಹಾರ, ಗೌರವ", "Spending on good causes, merit that offsets past faults, honours", 13),
}
WEAK = {
    1: ("ಸೀಮಿತತೆ ಅಥವಾ ಒಂಟಿತನ, ಭಯ, ಆತಂಕ, ಸ್ಥಾನ ಅಥವಾ ಕೆಲಸದಲ್ಲಿ ಹಿನ್ನಡೆ",
        "Restriction or withdrawal, fear, anxiety, setback in position or work", 15),
    2: ("ಆತುರದ ಮಾತು, ಕೊಟ್ಟ ಮಾತು ತಪ್ಪುವುದು, ಅತಿ ವೆಚ್ಚ, ಕಠಿಣ ಮಾತು, ಅಧಿಕಾರಿಗಳ ಭಯ",
        "Hasty speech, promises not kept, overspending, harsh words, fear of authority", 15),
    3: ("ತಪ್ಪು ಸಲಹೆ, ಗುಪ್ತ ವಿರೋಧ, ಪ್ರಯತ್ನಗಳಲ್ಲಿ ಹಿನ್ನಡೆ, ಸಹೋದರರೊಂದಿಗೆ ಒತ್ತಡ",
        "Bad advice, hidden opposition, setbacks in efforts, strain with siblings", 16),
    4: ("ತಾಯಿ ಮತ್ತು ಆಪ್ತರ ಬಗ್ಗೆ ಚಿಂತೆ, ಭೂಮಿ ಅಥವಾ ಮನೆಗೆ ಅಪಾಯ, ಜಲದ ಬಳಿ ಎಚ್ಚರ",
        "Worry for mother and close friends, risk to land or house, caution near water", 16),
    5: ("ಮಕ್ಕಳ ಬಗ್ಗೆ ಚಿಂತೆ, ಗೊಂದಲ, ಮೋಸ, ಅಲೆದಾಟ, ಅಧಿಕಾರಿಗಳ ಅಸಮಾಧಾನ",
        "Worry about children, confusion, deception, restless wandering, displeasure of authority", 17),
    6: ("ಹಿನ್ನಡೆ, ಕಳ್ಳತನ, ವಿವಾದ, ಅಪಕೀರ್ತಿ, ಕೆಳದರ್ಜೆಯ ಕೆಲಸ, ಗಾಯ",
        "Setbacks, theft, disputes, scandal, menial work, injuries", 17),
    7: ("ಸಂಗಾತಿಯೊಂದಿಗೆ ಅಗಲಿಕೆ ಅಥವಾ ಒತ್ತಡ, ಸಂಗದೋಷದಿಂದ ತೊಂದರೆ, ಅಲೆದಾಟ",
        "Separation or strain with spouse, trouble through wrong company, wandering", 18),
    8: ("ದುಃಖ, ತಪ್ಪು ನಿರ್ಣಯ, ಅಸೂಯೆ, ಧನಕೊರತೆ, ವ್ಯರ್ಥ ಪ್ರಯಾಣ, ನಿಂದೆ, ಅವಮಾನ",
        "Sorrow, poor judgement, jealousy, shortage of money, pointless travel, slander, humiliation", 18),
    9: ("ಇಷ್ಟದೇವತೆಯ ಅಸಂತೋಷ, ಕುಟುಂಬದಲ್ಲಿ ಒತ್ತಡ, ಧನಕೊರತೆ, ತಂದೆ ಮತ್ತು ಹಿರಿಯರ ಬಗ್ಗೆ ಚಿಂತೆ",
        "Displeasure of one's deity, strain in the family, shortage of money, worry for father and elders", 19),
    10: ("ಪ್ರಯತ್ನ ನಿಷ್ಫಲ, ಗೌರವ ಹಾನಿ, ಪರದೇಶ ವಾಸ, ದುರದೃಷ್ಟ",
         "Fruitless efforts, loss of honour, stay in far places, misfortune", 19),
    11: ("ಅಶುಭ ವಾರ್ತೆ, ಸಹೋದರರೊಂದಿಗೆ ಒತ್ತಡ, ಮಕ್ಕಳ ಬಗ್ಗೆ ಚಿಂತೆ, ಮೋಸ", "Bad news, strain with siblings, worry for children, deception", 20),
    12: ("ಧನ ನಷ್ಟ, ಅಗೌರವ, ಬಂಧನ, ನಾನಾ ಅನಾರೋಗ್ಯ", "Loss of wealth, dishonour, restraint, assorted ailments", 20),
}
# Areas needing care (health), from the weak-lord and weak-planet verses; wording is a pointer, not a diagnosis.
CARE_H = {
    1: ("ಒಟ್ಟಾರೆ ದೇಹಬಲ", "General vitality"), 2: ("ಕಣ್ಣು", "Eyes"), 5: ("ಹೊಟ್ಟೆ", "Stomach"),
    6: ("ನಾನಾ ಸಣ್ಣ ತೊಂದರೆಗಳು, ಗಾಯ", "Minor ailments, injuries"), 7: ("ಮೂತ್ರ-ಜನನಾಂಗ ಭಾಗ", "Urinary and reproductive areas"),
    8: ("ಮೂರ್ಛೆ ಮತ್ತು ಒಟ್ಟಾರೆ ಆರೋಗ್ಯ", "General health, faintness"), 11: ("ಕಿವಿ", "Ears"), 12: ("ನಾನಾ ಅನಾರೋಗ್ಯ", "General health"),
}
# Planet-wise results (ch.19): strong (kn, en, verse), weak (kn, en, verse), care areas
PL = {
    "Sun": (("ಧೈರ್ಯದ ಕಾರ್ಯಗಳಿಂದ ಲಾಭ, ಪ್ರಯಾಣ, ಅಧಿಕಾರಿಗಳ ಅನುಗ್ರಹ, ವ್ಯವಹಾರದಲ್ಲಿ ಜಯ", "Gain through bold action, travel, favour of authority, success in business", 6),
            ("ಕಲಹ, ಅಧಿಕಾರಿಗಳ ಅಸಮಾಧಾನ, ಚಂಚಲ ಮನಸ್ಸು, ಸ್ವತ್ತಿಗೆ ಅಗ್ನಿ ಭಯ", "Quarrels, displeasure of authority, restless mind, fire risk to belongings", 5),
            ("ಕಣ್ಣು, ಹೊಟ್ಟೆ, ಹಲ್ಲು", "Eyes, stomach, teeth")),
    "Moon": (("ಮನಃಶಾಂತಿ, ಯಶಸ್ಸು, ಉತ್ತಮ ಭೋಜನ, ಸಂಗಾತಿ-ಸಂತಾನ ಸುಖ, ಭೂಮಿ-ಪಶು ಲಾಭ", "Calm mind, success, good food, joy in spouse and children, gain of land and cattle", 7),
             ("ದುಷ್ಟರ ಸಂಗದಿಂದ ನಷ್ಟ", "Loss through wicked company", 19), ("ವಾತ ಸಂಬಂಧಿ ಸಮಸ್ಯೆ", "Wind (vata) disorders")),
    "Mars": (("ಭೂಮಿ-ಪಶು ಲಾಭ, ಧೈರ್ಯ, ಬೆಂಕಿ, ಆಯುಧ ಅಥವಾ ವೈದ್ಯ ಸಂಬಂಧಿ ಕೆಲಸದಿಂದ ಧನ", "Gain of land and cattle, courage, income from fire, arms or medicine related work", 9),
             ("ಸಹೋದರರೊಂದಿಗೆ ಕಲಹ, ಧನ ನಷ್ಟ, ಕೆಟ್ಟ ಸಹವಾಸ", "Quarrels with siblings, loss of wealth, poor company", 20),
             ("ಪಿತ್ತ, ರಕ್ತ, ಜ್ವರ", "Bile, blood, fever")),
    "Mercury": (("ಮಿತ್ರರು, ಸುಖ, ವಿದ್ವಾಂಸರಲ್ಲಿ ಕೀರ್ತಿ, ಹಿರಿಯರ ಅನುಗ್ರಹ, ವಾಕ್ಚಾತುರ್ಯ, ಸ್ಥಾನ ಏರಿಕೆ", "Friends, comfort, fame among scholars, elders' favour, eloquence, rising status", 10),
                ("ಅತಿ ಚಿಂತನೆ ಮತ್ತು ಚಂಚಲತೆ", "Over-thinking and restlessness", 24), ("ಪಿತ್ತ, ವಾತ, ಕಫ", "Heat, wind and phlegm")),
    "Jupiter": (("ಪುಣ್ಯಕಾರ್ಯ, ಸಂತಾನ, ರಾಜ ಗೌರವ, ವಾಹನ, ಬಂಧು-ಮಿತ್ರರ ಸಮಾಗಮ, ಇಷ್ಟಾರ್ಥ ಸಿದ್ಧಿ", "Meritorious acts, children, honour, vehicles, reunion with relatives and friends, wishes fulfilled", 11),
                ("ಹಿರಿಯರಿಂದ ಅಗಲಿಕೆ", "Distance from elders", 22), ("ಕಿವಿ, ಕಫ", "Ears, phlegm")),
    "Venus": (("ಭೋಗ-ಸುಖ, ವಾಹನ, ಆಭರಣ, ಧನ, ಶುಭಕಾರ್ಯ, ಪ್ರಯಾಣ, ಅಧಿಕಾರಿಗಳ ಉಡುಗೊರೆ", "Comforts, vehicles, ornaments, wealth, auspicious acts, journeys, gifts from authority", 12),
              ("ಹಿರಿಯರ ಬಗ್ಗೆ ಆತಂಕ", "Anxiety about elders", 26), ("", "")),
    "Saturn": (("ಸೇವಕರು, ಪಶು, ಜನಸಮೂಹದಿಂದ ಲಾಭ", "Gain through workers, cattle, public movement", 23),
               ("ಸಂಗಾತಿ-ಮಕ್ಕಳಿಗೆ ತೊಂದರೆ, ಕೃಷಿ ನಷ್ಟ, ಕೆಟ್ಟ ಸಹವಾಸ, ಸೇವಕರ ಅಗಲಿಕೆ, ಹಠಾತ್ ನಷ್ಟ", "Strain on spouse and children, farm loss, bad company, helpers leaving, sudden loss", 13),
               ("ವಾತ, ಕಫ", "Wind and phlegm")),
    "Rahu": (("ಸಮೃದ್ಧಿ, ಕೀರ್ತಿ, ಇಷ್ಟಾರ್ಥ ಸಿದ್ಧಿ (ಶುಭ ಗ್ರಹ ಸಂಬಂಧ ಮತ್ತು 6-8-12ರ ಹೊರಗೆ)", "Prosperity, fame, wishes fulfilled (with benefic link, outside 6-8-12)", 15),
             ("ಅಧಿಕಾರಿ-ಕಳ್ಳರಿಂದ ತೊಂದರೆ, ಅವಮಾನ, ಅಪವಾದ, ಸ್ಥಾನ ನಷ್ಟ, ವಿಫಲ ಪ್ರಯತ್ನ", "Trouble from authority or thieves, insult, scandal, loss of office, failed ventures", 14),
             ("ತಲೆ, ಕಣ್ಣು", "Head, eyes")),
    "Ketu": (("", "", 17), ("ವಿರೋಧಿಗಳು, ಗಾಯ, ಸುಳ್ಳು ಆರೋಪ, ಬೆಂಕಿ ಭಯ, ಸ್ಥಳಾಂತರ", "Opponents, wounds, false blame, fire risk, displacement", 17),
             ("ಹಲ್ಲು, ಕಾಲು, ಕಫ", "Teeth, legs, phlegm")),
}


def _state(p, lons, lagna, rating):
    """strong / weak / mixed, by Phaladeepika 20.14: own, exalted, friendly or good placement is strong;
    enemy or debilitated sign, combustion or houses 6, 8, 12 is weak."""
    sign = int(lons[p] // 30) % 12
    house = (sign - lagna) % 12 + 1
    if p in ("Rahu", "Ketu"):   # no dignity table for the nodes: use the overall strength rating and house
        if house in (6, 8, 12):
            return "weak"
        return {"great": "strong", "good": "strong", "hard": "weak"}.get(rating, "mixed")
    dig, _ = _dignity(p, sign, lons[p] % 30)
    strong = dig in ("exalted", "own", "moolatrikona", "friend") or house in (1, 4, 5, 7, 9, 10, 11)
    weak = dig in ("debilitated", "enemy") or house in (6, 8, 12)
    if p in COMBUST and p != "Moon":
        if abs((lons[p] - lons["Sun"] + 180) % 360 - 180) < COMBUST[p]:
            weak = True
    if strong and weak:
        return "mixed"
    if strong:
        return "strong"
    if weak:
        return "weak"
    return {"great": "strong", "good": "strong", "hard": "weak"}.get(rating, "mixed")


def _one(p, lons, lagna, rating, kn):
    i = 0 if kn else 1
    st = _state(p, lons, lagna, rating)
    best, care, areas, health = [], [], [], []
    pl_s, pl_w, pl_h = PL[p]
    if st in ("strong", "mixed") and pl_s[0]:
        best.append({"t": pl_s[i], "src": "%s 19.%d" % (NAME[i], pl_s[2])})
    if st in ("weak", "mixed"):
        care.append({"t": pl_w[i], "src": "%s 19.%d" % (NAME[i], pl_w[2])})
        if pl_h and pl_h[0]:
            health.append(pl_h[i])
    if p not in ("Rahu", "Ketu"):
        owned = sorted({(s - lagna) % 12 + 1 for s in range(12) if LORD[s] == p})
        for h in owned:
            a = AREA[h][i]
            if st in ("strong", "mixed"):
                s = STRONG[h]
                areas.append({"h": h, "area": a, "tone": "+", "t": s[i], "src": "%s 20.%d" % (NAME[i], s[2])})
            if st in ("weak", "mixed"):
                w = WEAK[h]
                areas.append({"h": h, "area": a, "tone": "-", "t": w[i], "src": "%s 20.%d" % (NAME[i], w[2])})
                if h in CARE_H:
                    health.append(CARE_H[h][i])
    return {"state": st, "best": best, "care": care, "areas": areas,
            "health": list(dict.fromkeys(health))}


# BPHS ch.47 (R. Santhanam / Girish Chand Sharma editions differ in numbering; this is the verse set 3-89)
# 47.5-6: favourable if the dasha lord is in lagna, exalted, own or a friendly sign; unfavourable in 6/8/12,
# debilitated or in an enemy sign.  47.7-89 add planet-wise houses that give the good results.
GOOD_H = {"Sun": (1, 4, 7, 10, 11), "Moon": (1, 4, 7, 10, 11, 9, 5, 2), "Mars": (1, 4, 7, 10, 11, 2, 3),
          "Mercury": (11, 5, 9), "Jupiter": (10, 5, 9), "Venus": (1, 4, 7, 10, 5, 9), "Saturn": (3, 11, 1, 4, 7, 10, 5, 9),
          "Rahu": (1, 4, 7, 10, 11, 3), "Ketu": (1, 4, 7, 10, 5, 9, 11, 3, 6)}
BAD_H = {"Ketu": (2, 8, 12)}


def _bphs(p, lons, lagna, retro):
    sign = int(lons[p] // 30) % 12
    house = (sign - lagna) % 12 + 1
    good = house in GOOD_H[p]
    bad = house in BAD_H.get(p, (6, 8, 12))
    if p not in ("Rahu", "Ketu"):
        dig, _ = _dignity(p, sign, lons[p] % 30)
        good = good or dig in ("exalted", "own", "moolatrikona", "friend")
        bad = bad or dig in ("debilitated", "enemy")
        if p in COMBUST and p != "Moon" and abs((lons[p] - lons["Sun"] + 180) % 360 - 180) < COMBUST[p]:
            bad = True
    st = "mixed" if good and bad else "strong" if good else "weak" if bad else "mixed"
    # 47.3-4: decanate of the planet decides which third of the dasha carries its results; reversed if retrograde
    d = int((lons[p] % 30) // 10)
    rev = bool(retro.get(p)) or p in ("Rahu", "Ketu")
    return st, (2 - d if rev else d), rev


def compute(lons, lagna, dasha_lords, lang="en", retro=None):
    retro = retro or {}
    kn = lang == "kn"
    out = {}
    for p in PLANETS:
        r = dasha_lords[p]["rating"]
        out[p] = _one(p, lons, lagna, r, kn)
        bs, part, rev = _bphs(p, lons, lagna, retro)
        out[p]["bphs"] = bs
        out[p]["part"] = part
        out[p]["rev"] = rev
        out[p]["conflict"] = bs != out[p]["state"] and "mixed" not in (bs, out[p]["state"])
    # Rahu and Ketu give the results of their sign lord as well (classical rule)
    for n in ("Rahu", "Ketu"):
        disp = LORD[int(lons[n] // 30) % 12]
        d = out[disp]
        out[n]["via"] = {"planet": KN[disp] if kn else disp, "areas": d["areas"], "state": d["state"]}
    return out


# ---------------------------------------------------------------------------------------------
# Antardasha rating, from BPHS ch.52-60 (same conditions are repeated for every dasha/antardasha pair):
#   favourable : AD lord exalted / own sign / own or exalted navamsa; in kendra, trikona or 11th from lagna;
#                in kendra, trikona, 2nd, 5th or 11th from the dasha lord; with the dasha lord; joined or
#                aspected by a benefic.
#   unfavourable: AD lord debilitated, in an enemy sign, combust, in 6/8/12 from lagna or from the dasha lord,
#                joined by a malefic with no benefic help.
#   caution    : AD lord rules the 2nd or 7th house (BPHS warns of "premature death" here; the app shows only
#                a health-caution flag, never a prediction).
BENEFIC = ("Jupiter", "Venus", "Mercury")
MALEFIC_ = ("Sun", "Mars", "Saturn", "Rahu", "Ketu")


def _ad_flags(ad, md, lons, lagna, kn):
    sg = lambda p: int(lons[p] // 30) % 12
    house = (sg(ad) - lagna) % 12 + 1
    g, b = [], []
    T = (lambda a, e: a if kn else e)
    if ad not in ("Rahu", "Ketu"):
        dig, _ = _dignity(ad, sg(ad), lons[ad] % 30)
        if dig in ("exalted", "own", "moolatrikona"):
            g.append(T("ಉಚ್ಚ ಅಥವಾ ಸ್ವರಾಶಿಯಲ್ಲಿ", "exalted or in own sign"))
        if dig == "debilitated":
            b.append(T("ನೀಚ ರಾಶಿಯಲ್ಲಿ", "debilitated"))
        if dig == "enemy":
            b.append(T("ಶತ್ರು ರಾಶಿಯಲ್ಲಿ", "in an enemy sign"))
        if ad in COMBUST and ad != "Moon" and abs((lons[ad] - lons["Sun"] + 180) % 360 - 180) < COMBUST[ad]:
            b.append(T("ಅಸ್ತ (ಸೂರ್ಯನ ಸಮೀಪ)", "combust"))
    if house in (1, 4, 7, 10, 5, 9, 11):
        g.append(T("ಲಗ್ನದಿಂದ %dನೇ ಭಾವ (ಕೇಂದ್ರ/ತ್ರಿಕೋಣ/ಲಾಭ)" % house, "house %d from lagna (kendra, trikona or 11th)" % house))
    elif house in (6, 8, 12):
        b.append(T("ಲಗ್ನದಿಂದ %dನೇ ಭಾವ (ದುಃಸ್ಥಾನ)" % house, "house %d from lagna (dusthana)" % house))
    if ad != md:
        gap = (sg(ad) - sg(md)) % 12 + 1
        if gap in (1, 4, 7, 10, 5, 9):
            g.append(T("ದಶಾನಾಥನಿಂದ %dನೇ ಭಾವ" % gap, "house %d from the dasha lord" % gap))
        elif gap in (6, 8, 12):
            b.append(T("ದಶಾನಾಥನಿಂದ %dನೇ ಭಾವ (ಅಶುಭ)" % gap, "house %d from the dasha lord (unfavourable)" % gap))
    # association
    ben = any(q in BENEFIC and q != ad and sg(q) == sg(ad) for q in PLANETS)
    jup_asp = ad != "Jupiter" and (sg(ad) - sg("Jupiter")) % 12 + 1 in (5, 7, 9)
    mal = any(q in MALEFIC_ and q != ad and sg(q) == sg(ad) for q in PLANETS)
    if ben or jup_asp:
        g.append(T("ಶುಭಗ್ರಹ ಯೋಗ ಅಥವಾ ದೃಷ್ಟಿ", "joined or aspected by a benefic"))
    if mal and not (ben or jup_asp):
        b.append(T("ಪಾಪಗ್ರಹ ಯೋಗ, ಶುಭ ದೃಷ್ಟಿ ಇಲ್ಲ", "joined by a malefic without benefic help"))
    care = False
    owned = {(s - lagna) % 12 + 1 for s in range(12) if LORD[s] == ad} if ad not in ("Rahu", "Ketu") else set()
    if owned & {2, 7}:
        care = True
    return g, b, care


def _w(flags, kn):
    # dignity / association count 1.5, house from lagna 1.0, house from dasha lord 0.75
    t = 0.0
    for f in flags:
        if "ದಶಾನಾಥ" in f or "dasha lord" in f:
            t += 0.75
        elif "ಲಗ್ನ" in f or "lagna" in f:
            t += 1.0
        else:
            t += 1.5
    return t


def pairs(lons, lagna, lang="en", PR=None):
    kn = lang == "kn"
    out = {}
    for md in PLANETS:
        out[md] = {}
        for ad in PLANETS:
            g, b, care = _ad_flags(ad, md, lons, lagna, kn)
            net = _w(g, kn) - _w(b, kn)
            if PR:
                net += 1.0 * (PR[md][ad]["ng"] - PR[md][ad]["nb"])
            if net >= 4.5:
                k = "great"
            elif net >= 1.5:
                k = "good"
            elif net > -1.0:
                k = "mixed"
            else:
                k = "hard"
            lab = {"great": ("ಅತಿಶುಭ", "Very favourable"), "good": ("ಶುಭ", "Favourable"),
                   "mixed": ("ಮಿಶ್ರ", "Mixed"), "hard": ("ಅಶುಭ", "Challenging")}[k][0 if kn else 1]
            note = []
            if g:
                note.append(("ಶುಭ: " if kn else "Favourable: ") + ", ".join(g))
            if b:
                note.append(("ಅಶುಭ: " if kn else "Unfavourable: ") + ", ".join(b))
            if care:
                note.append("ಭುಕ್ತಿನಾಥ ಧನ/ಕಳತ್ರ ಭಾವಾಧಿಪ: ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಎಚ್ಚರ ವಹಿಸಿ" if kn else
                            "AD lord rules the 2nd or 7th house: take care of health")
            note.append("ಆಧಾರ: ಬೃಹತ್ ಪಾರಾಶರ ಹೋರಾ ಅ.52-60" if kn else "Source: BPHS ch.52-60")
            out[md][ad] = {"score": net, "rating": k, "label": lab, "note": " | ".join(note),
                           "good": g, "bad": b, "care": care}
    return out


def lords(lons, lagna, lang="en"):
    """Mahadasha-lord rating by BPHS ch.47 (same condition set as the antardasha rule, plus the planet-wise
    houses of verses 7-89). Returns the same shape as dashaphala.compute()['lords']."""
    kn = lang == "kn"
    T = (lambda a, e: a if kn else e)
    out = {}
    for p in PLANETS:
        g, b, care = _ad_flags(p, p, lons, lagna, kn)
        house = (int(lons[p] // 30) % 12 - lagna) % 12 + 1
        std_good = (1, 4, 7, 10, 5, 9, 11)
        bad_h = BAD_H.get(p, (6, 8, 12))
        if house in GOOD_H[p] and house not in std_good:
            g.append(T("ಲಗ್ನದಿಂದ %dನೇ ಭಾವ (ಈ ಗ್ರಹಕ್ಕೆ ಶುಭ)" % house, "house %d from lagna (good for this planet)" % house))
        if p == "Ketu" and house in (6, 8, 12) and house not in bad_h:   # Ketu: 6th is good in BPHS 47.72-77
            b = [x for x in b if "6" not in x]
        net = _w(g, kn) - _w(b, kn)
        k = "great" if net >= 3.5 else "good" if net >= 1.5 else "mixed" if net > -1.0 else "hard"
        lab = {"great": ("ಅತಿಶುಭ", "Very favourable"), "good": ("ಶುಭ", "Favourable"),
               "mixed": ("ಮಿಶ್ರ", "Mixed"), "hard": ("ಅಶುಭ", "Challenging")}[k][0 if kn else 1]
        reasons = [{"s": "+", "t": x} for x in g] + [{"s": "-", "t": x} for x in b]
        if care:
            reasons.append({"s": "=", "t": T("ದಶಾನಾಥ ಧನ/ಕಳತ್ರ ಭಾವಾಧಿಪ: ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಎಚ್ಚರ ವಹಿಸಿ", "Dasha lord rules the 2nd or 7th house: take care of health")})
        reasons.append({"s": "=", "t": T("ಆಧಾರ: ಬೃಹತ್ ಪಾರಾಶರ ಹೋರಾ ಅ.47", "Source: BPHS ch.47")})
        out[p] = {"score": net, "rating": k, "label": lab, "house": house, "reasons": reasons}
    return out


# ---------------------------------------------------------------------------------------------
# Period facts and life-area marks (chart specific, so two periods read differently).
AREAS = [("career", (10,), ("ವೃತ್ತಿ", "Career")), ("money", (2, 11), ("ಧನ", "Money")),
         ("family", (7,), ("ದಾಂಪತ್ಯ", "Marriage")), ("children", (5,), ("ಸಂತಾನ", "Children")),
         ("home", (4,), ("ಮನೆ", "Home")), ("health", (1, 6, 8), ("ಆರೋಗ್ಯ", "Health"))]
KARAKA = {"Jupiter": {"children": 0.5, "money": 0.5}, "Venus": {"family": 0.5, "home": 0.4},
          "Sun": {"career": 0.5}, "Moon": {"home": 0.4}, "Saturn": {"career": 0.4}, "Mars": {"home": 0.3},
          "Mercury": {"career": 0.3}}
DIGN = {"exalted": ("ಉಚ್ಚ", "exalted"), "own": ("ಸ್ವರಾಶಿ", "own sign"), "moolatrikona": ("ಮೂಲತ್ರಿಕೋಣ", "moolatrikona"),
        "friend": ("ಮಿತ್ರರಾಶಿ", "friend's sign"), "enemy": ("ಶತ್ರುರಾಶಿ", "enemy's sign"),
        "debilitated": ("ನೀಚ", "debilitated"), "neutral": ("ಸಮರಾಶಿ", "neutral sign")}


def _tilt(score):
    return max(-1.0, min(1.0, score / 3.0))


def _planet_areas(p, lons, lagna, score):
    s = _tilt(score)
    res = {a: 0.0 for a, _, _ in AREAS}
    touched = {a: False for a, _, _ in AREAS}
    sign = int(lons[p] // 30) % 12
    house = (sign - lagna) % 12 + 1
    src = p
    w_own = 1.0
    if p in ("Rahu", "Ketu"):
        src, w_own = LORD[sign], 0.5
    owned = {(x - lagna) % 12 + 1 for x in range(12) if LORD[x] == src}
    for a, hs, _ in AREAS:
        for h in hs:
            if h in owned:
                res[a] += w_own * s * 1.0
                touched[a] = True
            if h == house:
                res[a] += 0.5 * s
                touched[a] = True
        k = KARAKA.get(p, {}).get(a)
        if k:
            res[a] += k * s
            touched[a] = True
    return res, touched


def _mark(v, t):
    if not t:
        return "none"
    return "good" if v >= 0.3 else "bad" if v <= -0.3 else "mid"


def _fact(p, lons, lagna, kn, retro):
    nm = KN[p] if kn else p
    sign = int(lons[p] // 30) % 12
    house = (sign - lagna) % 12 + 1
    bits = []
    if p in ("Rahu", "Ketu"):
        d = LORD[sign]
        bits.append(("%dನೇ ಭಾವದಲ್ಲಿ" % house) if kn else "in house %d" % house)
        bits.append(("%s ಫಲವನ್ನೂ ನೀಡುತ್ತಾನೆ" % KN[d]) if kn else "also gives the results of %s" % d)
    else:
        owned = sorted({(x - lagna) % 12 + 1 for x in range(12) if LORD[x] == p})
        os_ = (" ಮತ್ತು ".join(str(h) for h in owned) + "ನೇ ಭಾವಾಧಿಪ") if kn else "lord of " + " & ".join(str(h) for h in owned)
        bits.append(os_)
        bits.append(("%dನೇ ಭಾವದಲ್ಲಿ" % house) if kn else "in house %d" % house)
        dig, _ = _dignity(p, sign, lons[p] % 30)
        bits.append(DIGN[dig][0 if kn else 1])
        if p in COMBUST and p != "Moon" and abs((lons[p] - lons["Sun"] + 180) % 360 - 180) < COMBUST[p]:
            bits.append("ಅಸ್ತ" if kn else "combust")
        if retro.get(p):
            bits.append("ವಕ್ರಿ" if kn else "retrograde")
    return "%s: %s" % (nm, " · ".join(bits))


def periods(lons, lagna, lords_, lang="en", retro=None):
    kn = lang == "kn"
    retro = retro or {}
    pa, pt = {}, {}
    for p in PLANETS:
        pa[p], pt[p] = _planet_areas(p, lons, lagna, lords_[p]["score"])
    names = {a: nm[0 if kn else 1] for a, _, nm in AREAS}
    facts = {p: _fact(p, lons, lagna, kn, retro) for p in PLANETS}

    def pack(vals, touched):
        return {a: _mark(vals[a], touched[a]) for a, _, _ in AREAS}

    def verdict(marks):
        good = [names[a] for a, m in marks.items() if m == "good"]
        bad = [names[a] for a, m in marks.items() if m == "bad"]
        s = []
        if good:
            s.append(("ಬಲ: " if kn else "Strong: ") + ", ".join(good))
        if bad:
            s.append(("ಎಚ್ಚರ: " if kn else "Care: ") + ", ".join(bad))
        if not s:
            s.append("ವಿಶೇಷ ಒತ್ತು ಯಾವುದೇ ವಿಷಯದಲ್ಲಿ ಇಲ್ಲ" if kn else "No area stands out")
        return " · ".join(s)

    lord_out = {}
    for p in PLANETS:
        m = pack(pa[p], pt[p])
        lord_out[p] = {"marks": m, "fact": facts[p], "verdict": verdict(m)}
    pair_out = {}
    PR = pair_results(lons, lagna, retro, lang)
    for md in PLANETS:
        pair_out[md] = {}
        for ad in PLANETS:
            vals = {a: 0.4 * pa[md][a] + 0.6 * pa[ad][a] for a, _, _ in AREAS}
            tch = {a: pt[md][a] or pt[ad][a] for a, _, _ in AREAS}
            m = pack(vals, tch)
            rel = ""
            if md != ad:
                gap = (int(lons[ad] // 30) % 12 - int(lons[md] // 30) % 12) % 12 + 1
                rel = (" · ದಶಾನಾಥನಿಂದ %dನೇ ಭಾವ" % gap) if kn else " · house %d from the dasha lord" % gap
            pr = PR[md][ad]
            pair_out[md][ad] = {"marks": m, "fact": facts[ad] + rel, "verdict": verdict(m),
                                "good": pr["good"], "bad": pr["bad"], "refs": pr["refs"]}
    i = 0 if kn else 1
    events = {"good": [v[i] for k, v in TH_GOOD.items() if k != "comfort"], "bad": [v[i] for v in TH_BAD.values()]}
    return {"names": names, "order": [a for a, _, _ in AREAS], "lords": lord_out, "pairs": pair_out, "events": events}


# ---------------------------------------------------------------------------------------------
# Pair-specific outcomes from BPHS ch.52-60 (adrules.json is built by tools/build_adrules.py:
# structured conditions and outcome themes only, no book text).
import json as _json
import os as _os
try:
    ADRULES = _json.load(open(_os.path.join(_os.path.dirname(__file__), "adrules.json"), encoding="utf8"))
except Exception:
    ADRULES = {}
TH_GOOD = {"marriage": ("ವಿವಾಹ ಯೋಗ", "Marriage"), "children": ("ಸಂತಾನ ಸುಖ", "Children"), "house": ("ಗೃಹ ಲಾಭ", "A house"),
           "land": ("ಭೂಮಿ-ಪಶು ಲಾಭ", "Land and cattle"), "vehicle": ("ವಾಹನ", "Vehicles"), "wealth": ("ಧನ-ವಸ್ತ್ರ ಲಾಭ", "Wealth and goods"),
           "position": ("ಸ್ಥಾನ-ಗೌರವ", "Position and honour"), "victory": ("ವಿರೋಧಿಗಳ ಮೇಲೆ ಜಯ", "Victory over opponents"),
           "comfort": ("ಸುಖ-ನೆಮ್ಮದಿ", "Comfort and peace"), "dharma": ("ಧಾರ್ಮಿಕ ಕಾರ್ಯ", "Religious acts"), "health_ok": ("ಉತ್ತಮ ಆರೋಗ್ಯ", "Good health")}
TH_BAD = {"family_strain": ("ಕುಟುಂಬದಲ್ಲಿ ಒತ್ತಡ", "Strain in the family"), "wealth_loss": ("ಧನ ನಷ್ಟ", "Loss of wealth"),
          "kin_dispute": ("ಬಂಧು-ಸಹೋದರರೊಂದಿಗೆ ಕಲಹ", "Disputes with relatives"), "enemies_thieves": ("ವಿರೋಧಿ-ಕಳ್ಳರಿಂದ ತೊಂದರೆ", "Trouble from opponents or thieves"),
          "health_care": ("ಆರೋಗ್ಯದಲ್ಲಿ ಎಚ್ಚರ", "Health needing care"), "authority": ("ಅಧಿಕಾರಿಗಳ ಅಸಮಾಧಾನ", "Displeasure of authority"),
          "travel": ("ಅಲೆದಾಟ-ದೂರ ಪ್ರಯಾಣ", "Wandering or distant travel"), "mind": ("ಮಾನಸಿಕ ಒತ್ತಡ", "Mental strain"),
          "position_loss": ("ಸ್ಥಾನ ಹಾನಿ", "Loss of standing"), "mother": ("ತಾಯಿಯ ಬಗ್ಗೆ ಚಿಂತೆ", "Worry about mother")}


def _tok_true(t, ad, md, lons, lagna, rel_md, retro):
    sg = lambda p: int(lons[p] // 30) % 12
    hl = (sg(ad) - lagna) % 12 + 1
    hm = (sg(ad) - sg(md)) % 12 + 1
    h = hm if rel_md else hl
    node = ad in ("Rahu", "Ketu")
    dig = None if node else _dignity(ad, sg(ad), lons[ad] % 30)[0]
    owned = set() if node else {(x - lagna) % 12 + 1 for x in range(12) if LORD[x] == ad}
    if t == "exalted":
        return dig == "exalted"
    if t == "own":
        return dig in ("own", "moolatrikona")
    if t == "kendra":
        return h in (1, 4, 7, 10)
    if t == "trikona":
        return h in (1, 5, 9)
    if t == "labha":
        return h == 11
    if t == "dusthana":
        return h in (6, 8, 12)
    if t == "debil":
        return dig == "debilitated"
    if t == "enemy_rasi":
        return dig == "enemy"
    if t == "friend_rasi":
        return dig == "friend"
    if t == "combust":
        return (not node) and ad in COMBUST and ad != "Moon" and abs((lons[ad] - lons["Sun"] + 180) % 360 - 180) < COMBUST[ad]
    ben = any(q in BENEFIC and q != ad and sg(q) == sg(ad) for q in PLANETS) or (ad != "Jupiter" and (sg(ad) - sg("Jupiter")) % 12 + 1 in (5, 7, 9))
    mal = any(q in MALEFIC_ and q != ad and sg(q) == sg(ad) for q in PLANETS)
    if t == "benefic":
        return ben
    if t == "malefic":
        return mal
    if t == "no_benefic":
        return not ben
    if t == "waning":
        return ad == "Moon" and ((lons["Moon"] - lons["Sun"]) % 360) > 180
    if t == "weak":
        return dig in ("debilitated", "enemy") or hl in (6, 8, 12)
    if t == "lagna_lord":
        return LORD[lagna] == ad or sg(LORD[lagna]) == sg(ad) if False else (LORD[lagna] == ad or sg(ad) == sg(LORD[lagna]))
    if t == "md_lord_assoc":
        return ad != md and sg(ad) == sg(md)
    if t == "yogakaraka":
        return bool(owned & {4, 7, 10}) and bool(owned & {5, 9})
    if t == "lord_9_10":
        return bool(owned & {9, 10})
    if t == "maraka":
        return bool(owned & {2, 7})
    if t == "upachaya":
        return hl in (3, 6, 10, 11)
    return False


# A bundled outcome of a BPHS rule is kept for a period only when one of its two planets is linked to that
# matter in this chart: it rules or occupies one of the houses, or is the natural significator.
THEME_H = {"marriage": ({7}, {"Venus"}), "children": ({5}, {"Jupiter"}), "house": ({4}, {"Moon", "Mars", "Venus"}),
           "land": ({4}, {"Mars"}), "vehicle": ({4}, {"Venus"}), "wealth": ({2, 11}, {"Jupiter", "Venus"}),
           "position": ({10, 9, 1}, {"Sun"}), "victory": ({6, 3}, {"Mars"}), "dharma": ({9, 5}, {"Jupiter"}),
           "health_ok": ({1, 6}, {"Sun"}), "comfort": (None, None),
           "family_strain": ({7, 2, 5}, {"Venus"}), "wealth_loss": ({2, 11, 12}, set()), "kin_dispute": ({3, 11}, {"Mars"}),
           "enemies_thieves": ({6, 8}, {"Mars", "Saturn"}), "health_care": ({1, 6, 8}, {"Saturn", "Sun"}),
           "authority": ({10, 9}, {"Sun"}), "travel": ({3, 9, 12}, {"Rahu", "Ketu"}), "mind": ({4, 5, 1}, {"Moon", "Mercury"}),
           "position_loss": ({10, 1}, set()), "mother": ({4}, {"Moon"})}


def _linked(p, theme, lons, lagna):
    hs, kar = THEME_H[theme]
    if hs is None:
        return True
    if p in kar:
        return True
    sg = int(lons[p] // 30) % 12
    occ = (sg - lagna) % 12 + 1
    src = LORD[sg] if p in ("Rahu", "Ketu") else p
    owned = {(x - lagna) % 12 + 1 for x in range(12) if LORD[x] == src}
    return occ in hs or bool(owned & hs)


def pair_results(lons, lagna, retro, lang="en"):
    kn = lang == "kn"
    out = {}
    for md in PLANETS:
        out[md] = {}
        for ad in PLANETS:
            good, bad, refs = [], [], []
            ng = nb = 0
            for r in ADRULES.get(md, {}).get(ad, []):
                if md == ad and r["rel_md"]:
                    continue
                if any(_tok_true(t, ad, md, lons, lagna, r["rel_md"], retro) for t in r["tokens"]):
                    tgt, tab = (good, TH_GOOD) if r["pol"] == "good" else (bad, TH_BAD)
                    if r["pol"] == "good":
                        ng += 1
                    else:
                        nb += 1
                    for th in r["themes"]:
                        if th in THEME_H and not (_linked(ad, th, lons, lagna) or _linked(md, th, lons, lagna)):
                            continue
                        if th in tab and tab[th][0 if kn else 1] not in tgt:
                            tgt.append(tab[th][0 if kn else 1])
                    ref = "%d.%s" % (r["ch"], r["verse"])
                    if ref not in refs:
                        refs.append(ref)
            out[md][ad] = {"good": good, "bad": bad, "refs": refs, "ng": ng, "nb": nb}
    return out
