"""Result of a sub-period (bhukti) by where the sub-period lord stands from the dasha lord, from Sarvartha Chintamani
(Venkatesha Sharma; J. N. Bhasin's translation), the chapter on sub-periods.  The 12 positions are counted by sign from the
dasha lord; the book separates benefic and malefic sub-period lords and adds the effect of strength (own or exalted sign).
Lines on death, loss of wife or son and the like are softened into areas needing care with a safeguard."""
from dashaphala import KN as PKN, LORD, EXALT, DEBIL

SRC = ("ಸರ್ವಾರ್ಥ ಚಿಂತಾಮಣಿ", "Sarvartha Chintamani")
# position -> {kind: (kn, en)} ; kind: B benefic, M malefic, S strong (own/exalted) any, A any
R = {
 1: {"A": ("c", "ದಶಾನಾಥನೊಂದಿಗೆ ಇರುವ ಭುಕ್ತಿ: ಕುಟುಂಬ ಮತ್ತು ಧನದಲ್ಲಿ ಒತ್ತಡ, ಪ್ರಯತ್ನಗಳಿಗೆ ಅಡ್ಡಿ, ಅನಿರೀಕ್ಷಿತ ಆರೋಪದ ಸಾಧ್ಯತೆ. ಎಚ್ಚರ: ಜಾಮೀನು ಮತ್ತು ದೊಡ್ಡ ಭರವಸೆ ತಪ್ಪಿಸಿ, ವ್ಯವಹಾರ ಲಿಖಿತವಾಗಿರಲಿ, ಕಾಯ್ದಿರಿಸಿದ ಹಣ ಇರಲಿ.",
         "The sub-period lord stands with the dasha lord: strain in family and money, efforts feel blocked, a chance of unexpected blame. Care: avoid guarantees and large promises, keep dealings in writing and hold a reserve.")},
 2: {"A": ("g", "ದಶಾನಾಥನಿಂದ ೨ನೇ ಸ್ಥಾನ: ಮೃದು ಸ್ವಭಾವ, ಒಳ್ಳೆಯ ಆಹಾರ-ವಸ್ತ್ರ, ಇತರರಿಗೆ ಸಹಾಯ, ಸ್ವಜನರ ಸ್ನೇಹ ಮತ್ತು ಮನೆಯಲ್ಲಿ ಸಂತೋಷ.",
         "Second from the dasha lord: a gentle manner, good food and clothing, helping others, friendship of one's own people and a happy home.")},
 3: {"A": ("g", "ದಶಾನಾಥನಿಂದ ೩ನೇ ಸ್ಥಾನ: ಅಧಿಕಾರಿಗಳ ಮತ್ತು ಸ್ನೇಹಿತರ ಬೆಂಬಲ, ಧನ ಲಾಭ, ಉಡುಪು-ಆಹಾರದ ಸುಖ.",
         "Third from the dasha lord: support from authorities and friends, gain of money and comfort in dress and food.")},
 4: {"S": ("g", "ದಶಾನಾಥನಿಂದ ೪ನೇ ಸ್ಥಾನ, ಭುಕ್ತಿನಾಥ ಬಲಿಷ್ಠ: ಮನೆ, ವಾಹನ, ಕುಟುಂಬ ಸುಖ ಮತ್ತು ಧರ್ಮಬುದ್ಧಿ.",
         "Fourth from the dasha lord, the sub-period lord strong: home, vehicle, family comfort and a righteous bent."),
     "W": ("c", "ದಶಾನಾಥನಿಂದ ೪ನೇ ಸ್ಥಾನ, ಭುಕ್ತಿನಾಥ ಬಲಹೀನ ಅಥವಾ ಪಾಪಗ್ರಹ: ಮನೆ-ವಾಹನ ಸುಖ ಅರ್ಧಮಟ್ಟಿಗೆ ಮಾತ್ರ. ಎಚ್ಚರ: ಮನೆ ಮತ್ತು ವಾಹನದ ಖರ್ಚನ್ನು ಮುಂಚಿತವಾಗಿ ಯೋಜಿಸಿ.",
         "Fourth from the dasha lord, the sub-period lord weak or a malefic: home and vehicle comforts come only in part. Care: plan home and vehicle spending ahead.")},
 5: {"B": ("g", "ದಶಾನಾಥನಿಂದ ೫ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ಮಕ್ಕಳ ವಿಷಯದಲ್ಲಿ ಶುಭ, ವಿದ್ಯೆ ಮತ್ತು ಸುಖ.",
         "Fifth from the dasha lord, a benefic sub-period lord: good news about children, learning and comfort."),
     "M": ("c", "ದಶಾನಾಥನಿಂದ ೫ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಮಕ್ಕಳ ವಿಷಯದಲ್ಲಿ ಚಿಂತೆ. ಎಚ್ಚರ: ಮಕ್ಕಳ ಆರೋಗ್ಯ ಮತ್ತು ವಿದ್ಯೆಗೆ ಹೆಚ್ಚು ಗಮನ ಮತ್ತು ತಾಳ್ಮೆ ಇರಲಿ.",
         "Fifth from the dasha lord, a malefic sub-period lord: worry about children. Care: give children's health and studies extra attention and patience.")},
 6: {"M": ("c", "ದಶಾನಾಥನಿಂದ ೬ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಸಾಲ, ಕಳ್ಳತನ, ದೈಹಿಕ ತೊಂದರೆ ಮತ್ತು ಸ್ಥಾನದಲ್ಲಿ ಅಸ್ಥಿರತೆ. ಎಚ್ಚರ: ಸಾಲ ತಪ್ಪಿಸಿ, ಬೆಲೆಬಾಳುವ ವಸ್ತು ಭದ್ರವಾಗಿರಲಿ, ಆರೋಗ್ಯ ತಪಾಸಣೆ ಸಮಯಕ್ಕೆ ಮಾಡಿಸಿ.",
         "Sixth from the dasha lord, a malefic sub-period lord: debts, theft, bodily troubles and a shaky position. Care: avoid loans, keep valuables secure and keep health check-ups on time."),
     "S": ("g", "ದಶಾನಾಥನಿಂದ ೬ನೇ ಸ್ಥಾನ, ಭುಕ್ತಿನಾಥ ಶುಭ ಮತ್ತು ಬಲಿಷ್ಠ: ಸುಖ ವೃದ್ಧಿ, ಮಿತ್ರರು ಮತ್ತು ಮಕ್ಕಳ ಲಾಭ.",
         "Sixth from the dasha lord, a strong benefic sub-period lord: comforts grow, with gains in friends and children.")},
 7: {"M": ("c", "ದಶಾನಾಥನಿಂದ ೭ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಸಂಗಾತಿ, ಧನ ಮತ್ತು ಬಂಧುಗಳ ವಿಷಯದಲ್ಲಿ ಒತ್ತಡ, ಅಧಿಕಾರಿಗಳಿಂದ ತೊಂದರೆ. ಎಚ್ಚರ: ಮನೆಯಲ್ಲಿ ತಾಳ್ಮೆಯ ಮಾತು, ಸರ್ಕಾರಿ ದಾಖಲೆ ಸರಿಯಾಗಿರಲಿ.",
         "Seventh from the dasha lord, a malefic sub-period lord: strain over spouse, money and relatives and trouble from authorities. Care: patient talk at home and government papers in order."),
     "B": ("g", "ದಶಾನಾಥನಿಂದ ೭ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ಸುಖ, ಆಭರಣ ಮತ್ತು ವಸ್ತ್ರ ಲಾಭ.",
         "Seventh from the dasha lord, a benefic sub-period lord: comfort, ornaments and clothes.")},
 8: {"B": ("c", "ದಶಾನಾಥನಿಂದ ೮ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ಭುಕ್ತಿಯ ಮೊದಲರ್ಧ ಸುಖ, ಕೊನೆಯರ್ಧ ತೊಂದರೆ. ಎಚ್ಚರ: ಮುಖ್ಯ ಕೆಲಸಗಳನ್ನು ಮೊದಲರ್ಧದಲ್ಲಿ ಮುಗಿಸಿ.",
         "Eighth from the dasha lord, a benefic sub-period lord: the first half is comfortable and the second half harder. Care: finish important work in the first half."),
     "M": ("c", "ದಶಾನಾಥನಿಂದ ೮ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ತೊಂದರೆ, ಆಹಾರ ಶುದ್ಧತೆ, ಕಳ್ಳತನ, ಬೆಂಕಿ ಮತ್ತು ಅಧಿಕಾರಿಗಳ ಕಿರುಕುಳ. ಎಚ್ಚರ: ಆಹಾರ ಶುದ್ಧವಾಗಿರಲಿ, ವಿದ್ಯುತ್-ಅಡುಗೆ ಸುರಕ್ಷತೆ ನೋಡಿ, ಮನೆ ಭದ್ರವಾಗಿರಲಿ.",
         "Eighth from the dasha lord, a malefic sub-period lord: troubles, food hygiene, theft, fire and pressure from authorities. Care: keep food clean, check electrical and kitchen safety and keep the home secure.")},
 9: {"M": ("c", "ದಶಾನಾಥನಿಂದ ೯ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಅದೃಷ್ಟ ಕಡಿಮೆ ಎನಿಸುವುದು, ವೃತ್ತಿಯಲ್ಲಿ ಹಿನ್ನಡೆ, ಮನೋವ್ಯಥೆ. ಎಚ್ಚರ: ದೊಡ್ಡ ಬದಲಾವಣೆ ಮುಂದೂಡಿ, ಹಿರಿಯರ ಮತ್ತು ಗುರುಗಳ ಸಲಹೆ ಪಡೆಯಿರಿ.",
         "Ninth from the dasha lord, a malefic sub-period lord: luck feels low, a setback at work and a worried mind. Care: put off big changes and take counsel from elders and teachers."),
     "B": ("g", "ದಶಾನಾಥನಿಂದ ೯ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ಮಂಗಳಕಾರ್ಯ, ಧಾರ್ಮಿಕ ಕಾರ್ಯ, ಯಜ್ಞ ಮತ್ತು ದಾನಕ್ಕೆ ಅನುಕೂಲ.",
         "Ninth from the dasha lord, a benefic sub-period lord: favours auspicious events, religious rites and charity.")},
 10: {"M": ("c", "ದಶಾನಾಥನಿಂದ ೧೦ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಸತ್ಕಾರ್ಯದಿಂದ ಜಾರುವ ಅಪಾಯ, ಅಪಕೀರ್ತಿ. ಎಚ್ಚರ: ನಡತೆ ಮತ್ತು ಮಾತಿನಲ್ಲಿ ಜಾಗ್ರತೆ, ಸಾರ್ವಜನಿಕ ವಿಷಯಗಳಲ್ಲಿ ಪಾರದರ್ಶಕತೆ.",
          "Tenth from the dasha lord, a malefic sub-period lord: a risk of slipping from good conduct and of a poor name. Care: watch conduct and speech and stay transparent in public matters."),
      "B": ("g", "ದಶಾನಾಥನಿಂದ ೧೦ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ಸುಖ ಮತ್ತು ಸಾರ್ವಜನಿಕ ಸೇವೆಯಿಂದ ಪುಣ್ಯ.",
          "Tenth from the dasha lord, a benefic sub-period lord: comfort and merit through public service.")},
 11: {"M": ("g", "ದಶಾನಾಥನಿಂದ ೧೧ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ಸುಖ, ಉತ್ತಮ ಅವಕಾಶ, ಅಧಿಕಾರಿಗಳ ಕೃಪೆ ಮತ್ತು ಕುಟುಂಬ ವೃದ್ಧಿ.",
          "Eleventh from the dasha lord, a malefic sub-period lord: comfort, better prospects, favour of authorities and a growing family.")},
 12: {"M": ("c", "ದಶಾನಾಥನಿಂದ ೧೨ನೇ ಸ್ಥಾನ, ಪಾಪಗ್ರಹ ಭುಕ್ತಿನಾಥ: ದುಃಖ, ಧನ ನಷ್ಟ, ಅಧಿಕಾರಿಗಳ ಶಿಕ್ಷೆ ಮತ್ತು ಸ್ಥಾನ ನಷ್ಟದ ಭಯ. ಎಚ್ಚರ: ಖರ್ಚು ಮಿತವಾಗಿರಲಿ, ನಿಯಮ ಮತ್ತು ತೆರಿಗೆ ಕಾಲಕ್ಕೆ ಪಾಲಿಸಿ.",
          "Twelfth from the dasha lord, a malefic sub-period lord: sorrow, loss of money, trouble from authorities and a fear of losing position. Care: keep spending modest and follow rules and tax dates on time."),
      "B": ("g", "ದಶಾನಾಥನಿಂದ ೧೨ನೇ ಸ್ಥಾನ, ಶುಭ ಭುಕ್ತಿನಾಥ: ವಾಹನ, ಭೋಗ ಮತ್ತು ಅದೃಷ್ಟ.",
          "Twelfth from the dasha lord, a benefic sub-period lord: vehicle, enjoyment and luck.")},
}
MAL = ("Sun", "Mars", "Saturn", "Rahu", "Ketu")


def rel(md, ad, lons, lang="en"):
    """(tone, text) for the sub-period lord ad in the dasha of md, or None."""
    if md == ad:
        return None
    i = 0 if lang == "kn" else 1
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    pos = (sg[ad] - sg[md]) % 12 + 1
    ben = ad in ("Jupiter", "Venus", "Mercury") or (ad == "Moon" and (lons["Moon"] - lons["Sun"]) % 360 < 180)
    strong = ad not in ("Rahu", "Ketu") and (LORD[sg[ad]] == ad or EXALT.get(ad) == sg[ad])
    weak = ad not in ("Rahu", "Ketu") and DEBIL.get(ad) == sg[ad]
    d = R.get(pos)
    if not d:
        return None
    pick = None
    if pos == 1:
        pick = d["A"]
    elif pos in (2, 3):
        pick = d["A"]
    elif pos == 4:
        pick = d["S"] if strong else d["W"]
    elif pos == 6:
        pick = d["M"] if not ben else (d["S"] if strong else None)
    elif pos == 7:
        pick = d["B"] if ben and not weak and not _enemy(ad, sg) else (d["M"] if not ben else None)
    elif pos == 11:
        pick = d["M"] if not ben else None
    else:
        pick = d["B"] if ben else d["M"]
    if not pick:
        return None
    return pick[0], pick[1 + i]


def _enemy(ad, sg):
    try:
        from dashaphala import _rel
        return _rel(ad, LORD[sg[ad]]) == "enemy"
    except Exception:
        return False
