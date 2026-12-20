"""Sources of income and livelihood from Brihat Jataka (Varahamihira; English translation with notes by
V. Subrahmanya Sastri), Adhyaya X (Karmajiva), slokas 1-3, book pp.214-217.
Sl.1: the strongest planet in the 10th from the Lagna or the Moon shows the source of gain.
Sl.2-3: the lord of the 10th from the Lagna, the Sun or the Moon (the strongest), and the lord of the navamsa that
lord occupies, shows the livelihood. Bhattotpala (in the notes) says each of the three 10th lords should be read."""
from dashaphala import KN as PKN, LORD
import chart as CH

SRC = ("ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ X, ಶ್ಲೋ 1–3, ಪು. 214–217", "Brihat Jataka Ch. X, sl.1-3, pp.214-217")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
INC = {
 "Sun": ("ತಂದೆಯ ಮೂಲಕ ಅಥವಾ ಪಿತ್ರಾರ್ಜಿತ", "through the father, or inherited"),
 "Moon": ("ತಾಯಿಯ ಮೂಲಕ", "through the mother"),
 "Mars": ("ಪ್ರತಿಸ್ಪರ್ಧಿಗಳು ಅಥವಾ ಶತ್ರುಗಳ ಮೂಲಕ", "through rivals or adversaries"),
 "Mercury": ("ಮಿತ್ರರ ಮೂಲಕ", "through friends"),
 "Jupiter": ("ಸಹೋದರರ ಮೂಲಕ", "through brothers"),
 "Venus": ("ಪತ್ನಿಯ ಮೂಲಕ", "through the wife"),
 "Saturn": ("ಅಧೀನರು ಅಥವಾ ಸೇವಕರ ಮೂಲಕ", "through subordinates or servants")}
WORK = {
 "Sun": ("ಹುಲ್ಲು, ಚಿನ್ನ, ಉಣ್ಣೆ, ಔಷಧ ಮೊದಲಾದವುಗಳ ವ್ಯವಹಾರ", "dealing in grass, gold, wool, medicine and the like"),
 "Moon": ("ಕೃಷಿ, ಶಂಖ, ಮುತ್ತು, ಮೀನು ಮೊದಲಾದ ಜಲೋತ್ಪನ್ನ ವಸ್ತುಗಳು, ಸ್ತ್ರೀಯರ ಮೂಲಕ", "agriculture, goods from water (conch, pearls, fish), or through women"),
 "Mars": ("ಲೋಹದ ಕೆಲಸ, ಉಗ್ರ ಕಾರ್ಯಗಳು (ಸುಡುವುದು, ಯುದ್ಧ ಮೊದಲಾದವು)", "metal work and forceful occupations such as fighting"),
 "Mercury": ("ಬರವಣಿಗೆ, ಗಣಿತ ಜ್ಞಾನ, ಕಾವ್ಯ ಮತ್ತು ಕಲೆಗಳು", "writing, mathematics, poetry and the arts"),
 "Jupiter": ("ಬ್ರಾಹ್ಮಣರು, ದೇವತಾ ಕಾರ್ಯ, ವಿದ್ವಾಂಸರು, ಗಣಿ ಮತ್ತು ಧಾರ್ಮಿಕ ಕರ್ಮಗಳ ಮೂಲಕ", "through Brahmins, worship of deities, learned men, mines and religious acts"),
 "Venus": ("ಮಾಣಿಕ್ಯ, ಬೆಳ್ಳಿ ಮೊದಲಾದವುಗಳ ವ್ಯವಹಾರ, ಹಸು ಮತ್ತು ಎಮ್ಮೆ ಸಾಕಣೆ", "dealing in rubies and silver, rearing cows and buffaloes"),
 "Saturn": ("ಶ್ರಮದ ಕೆಲಸ, ಭಾರ ಹೊರುವ ಕಾರ್ಯ", "labour-heavy work and carrying burdens")}


def _nav_lord(lon):
    return ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"][CH.navamsa_rasi(lon)]


def compute(lons, lagna, rows, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    ratio = {r["planet"]: r["ratio"] for r in rows}
    nm = lambda p: PKN[p] if kn else p
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    moon = sg["Moon"]
    out = {"income": None, "work": [], "source": SRC[i]}
    # sl.1: strongest planet in the 10th from the Lagna or the Moon
    cand = [p for p in SEVEN if (sg[p] - lagna) % 12 == 9 or (sg[p] - moon) % 12 == 9]
    if cand:
        p = max(cand, key=lambda q: ratio.get(q, 0))
        out["income"] = {"planet": nm(p), "text": INC[p][i]}
    # sl.2-3: 10th lords from the Lagna, Sun and Moon; livelihood of the lord of the navamsa each occupies
    seen = []
    for label, base in (("Lagna", lagna), ("Sun", sg["Sun"]), ("Moon", moon)):
        lord = LORD[(base + 9) % 12]
        nl = _nav_lord(lons[lord])
        seen.append((label, lord, nl))
    best = max(seen, key=lambda x: ratio.get(x[1], 0))
    lab = {"Lagna": ("ಲಗ್ನದಿಂದ", "from the Lagna"), "Sun": ("ಸೂರ್ಯನಿಂದ", "from the Sun"), "Moon": ("ಚಂದ್ರನಿಂದ", "from the Moon")}
    done = set()
    for k, (label, lord, nl) in enumerate([best] + [s for s in seen if s is not best]):
        if nl in done:
            continue
        done.add(nl)
        out["work"].append({"main": k == 0, "from": lab[label][i], "lord": nm(lord), "navamsa_lord": nm(nl), "text": WORK[nl][i]})
    return out
