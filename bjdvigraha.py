"""Two-planet conjunctions (planets in the same sign) from Brihat Jataka (Varahamihira; English translation with
notes by V. Subrahmanya Sastri), Adhyaya XIV (Dvigraha), slokas 1-5, book pp.296-301.
Moon + Saturn (a line on the mother's remarriage) is left out. Same output shape as conjunct.compute."""
from dashaphala import KN as PKN

ORDER = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
# (planet a, planet b): (sloka, page, good (kn, en), care (kn, en))
P = {
 ("Sun", "Moon"): (1, 296, ("ಯಂತ್ರ ಮತ್ತು ಶಿಲ್ಪ ಕೆಲಸದಲ್ಲಿ ಕೌಶಲ", "skilled in machinery and stone work"), None),
 ("Sun", "Mars"): (1, 296, None, ("ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "an inclination toward wrongful deeds")),
 ("Sun", "Mercury"): (1, 296, ("ಜಾಣ, ಬುದ್ಧಿವಂತ, ಕೀರ್ತಿವಂತ ಮತ್ತು ಸುಖಿ", "clever, intelligent, famous and happy"), None),
 ("Sun", "Jupiter"): (1, 296, None, ("ಕಠಿಣ ಸ್ವಭಾವ; ಇತರರ ಕೆಲಸದಲ್ಲಿ ತೊಡಗುವುದು", "a harsh nature; busy with other people's work")),
 ("Sun", "Venus"): (1, 296, ("ರಂಗಭೂಮಿ ಅಥವಾ ಆಯುಧಗಳ ಮೂಲಕ ಸಂಪಾದನೆ", "income through the stage or through weapons"), None),
 ("Sun", "Saturn"): (1, 296, ("ಲೋಹ ಕೆಲಸ ಮತ್ತು ವಿವಿಧ ಪಾತ್ರೆ ಸಾಮಗ್ರಿಗಳಲ್ಲಿ ಕುಶಲ", "skilled in metals and in various kinds of vessels"), None),
 ("Moon", "Mars"): (2, 297, ("ಸುತ್ತಿಗೆ, ನೇಗಿಲು ಮೊದಲಾದ ಒರಟು ಸಾಧನ, ಮದ್ಯ ಮತ್ತು ಮಣ್ಣಿನ ಪಾತ್ರೆಗಳ ವ್ಯವಹಾರ", "dealing in hammers, ploughs and other rough tools, drinks and earthen pots"), ("ತಾಯಿಯ ಮಾತು ಕೇಳದಿರುವ ಪ್ರವೃತ್ತಿ", "a tendency not to follow the mother's wishes")),
 ("Moon", "Mercury"): (2, 297, ("ಮಧುರ ಮಾತು, ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ ಚತುರ, ಅದೃಷ್ಟ ಮತ್ತು ಕೀರ್ತಿ", "sweet speech, clever in interpretation, good fortune and fame"), None),
 ("Moon", "Jupiter"): (2, 297, ("ಶತ್ರುಗಳನ್ನು ಮೀರಿಸುವವನು, ಕುಟುಂಬದ ಮುಖ್ಯಸ್ಥ, ಧನವಂತ", "overcomes rivals; head of the family; wealthy"), ("ಚಂಚಲ ಮನಸ್ಸು", "a fickle mind")),
 ("Moon", "Venus"): (2, 297, ("ನೇಯ್ಗೆ, ಹೊಲಿಗೆ ಮತ್ತು ಬಟ್ಟೆ ಬಣ್ಣ ಹಾಕುವ ಕೆಲಸದಲ್ಲಿ ಕುಶಲ", "skilled in weaving, tailoring and dyeing cloth"), None),
 ("Mars", "Mercury"): (3, 298, ("ಗಿಡಮೂಲಿಕೆ, ತೊಗಟೆ, ಎಣ್ಣೆ ಮತ್ತು ಔಷಧಗಳ ವ್ಯವಹಾರ; ಮಲ್ಲಯುದ್ಧದಲ್ಲಿ ಚತುರ", "dealing in herbs, bark, oils and drugs; clever at boxing"), None),
 ("Mars", "Jupiter"): (3, 298, ("ನಗರದ ನಾಯಕ, ಆಡಳಿತಗಾರ ಅಥವಾ ಧನವಂತ ವಿದ್ವಾಂಸ", "a leader of a city, a ruler, or a wealthy learned Brahmin"), None),
 ("Mars", "Venus"): (3, 298, ("ಕುಶಲ; ಪಶುಪಾಲನೆ ಅಥವಾ ಮಲ್ಲವಿದ್ಯೆಯ ಕಡೆ ಒಲವು", "skilful; leaning toward herding or wrestling"), ("ಪರರ ಹೆಂಡತಿಯರ ಕಡೆ ಅಥವಾ ಜೂಜಿನ ಕಡೆ ಒಲವು", "a pull toward others' wives or gambling")),
 ("Mars", "Saturn"): (4, 299, None, ("ದುಃಖ, ಅಸತ್ಯ ಭಾಷಣ ಮತ್ತು ಇತರರ ತಿರಸ್ಕಾರದ ಪ್ರವೃತ್ತಿ", "a tendency to sorrow, untruthful speech and others' disregard")),
 ("Mercury", "Jupiter"): (4, 299, ("ನಾಟಕ, ಸಂಗೀತ ಮತ್ತು ನೃತ್ಯ ಕಲೆಯಲ್ಲಿ ಆಸಕ್ತಿ ಮತ್ತು ಪರಿಣತಿ", "interest and skill in drama, music and dance"), None),
 ("Mercury", "Venus"): (4, 299, ("ವಾಕ್ಚತುರ, ಭೂಮಿ ಹೊಂದಿದವನು, ಸಭೆಯ ಮುಖ್ಯಸ್ಥ", "eloquent, owns land, head of an assembly"), None),
 ("Mercury", "Saturn"): (4, 300, None, ("ಇತರರನ್ನು ಮೋಸಗೊಳಿಸುವ ಚಾತುರ್ಯ ಮತ್ತು ಹಿರಿಯರ ಮಾತಿಗೆ ಅವಿಧೇಯತೆ", "cleverness in deceiving others and disobedience to superiors")),
 ("Jupiter", "Venus"): (4, 300, ("ಉತ್ತಮ ವಿದ್ಯೆ, ಧನ, ಪತ್ನಿ ಮತ್ತು ಅನೇಕ ಸದ್ಗುಣಗಳು", "good learning, wealth, a wife and many good qualities"), None),
 ("Jupiter", "Saturn"): (4, 300, ("ಕ್ಷೌರ, ಕುಂಬಾರಿಕೆ ಅಥವಾ ಅಡುಗೆಯಂತಹ ಸೇವಾ ವೃತ್ತಿಗಳು", "service trades such as barbering, pottery or cooking"), None),
 ("Venus", "Saturn"): (5, 301, ("ತರುಣ ಸ್ತ್ರೀಯ ಮೂಲಕ ಧನ ವೃದ್ಧಿ; ಬರವಣಿಗೆ ಮತ್ತು ಚಿತ್ರಕಲೆಯಲ್ಲಿ ಕುಶಲ", "wealth growing through a young woman; skilled in writing and painting"), None),
}


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    sign = {p: int(lons[p] // 30) % 12 for p in ORDER}
    out = []
    for a in range(7):
        for b in range(a + 1, 7):
            pa, pb = ORDER[a], ORDER[b]
            if sign[pa] != sign[pb] or (pa, pb) not in P:
                continue
            sl, pg, good, care = P[(pa, pb)]
            out.append({"pair": f"{PKN[pa]} + {PKN[pb]}" if kn else f"{pa} + {pb}", "house": (sign[pa] - lagna) % 12 + 1,
                        "good": [good[i]] if good else [], "care": [care[i]] if care else [],
                        "source": f"{'ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ' if kn else 'Brihat Jataka Ch.'} XIV, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
