"""Jaimini Sutras (English translation with notes by P. S. Sastri), Adhyaya 1 Pada 1-2.
Su.11: of the seven planets Sun..Saturn, the one with the most degrees in its sign is the Atmakaraka; the rest follow in
descending order (Amatya, Bhratri, Matri, Putra, Gnati, Dara). Su.14-20: planet with the Atmakaraka in the navamsa
(Karakamsa) shows the line of work. Su.72-76: worship (ishta devata) from the planet in the Karakamsa.
Su.64-65: malefics or benefics in the 3rd from Karakamsa. Su.43: exalted planet in the 4th. Su.48-49: 9th from Karakamsa.
Only tendencies. Verses on theft, arson, snake-bite, disease and the wife's body are deliberately not used."""
import chart as CH
from dashaphala import KN as PKN, EXALT
import names as N

SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
ROLES = [("Atmakaraka", "ಆತ್ಮಕಾರಕ", "the self"), ("Amatyakaraka", "ಅಮಾತ್ಯಕಾರಕ", "career and advisers"),
         ("Bhratrikaraka", "ಭ್ರಾತೃಕಾರಕ", "brothers and sisters"), ("Matrikaraka", "ಮಾತೃಕಾರಕ", "mother"),
         ("Putrakaraka", "ಪುತ್ರಕಾರಕ", "children"), ("Gnatikaraka", "ಜ್ಞಾತಿಕಾರಕ", "relatives"),
         ("Darakaraka", "ದಾರಕಾರಕ", "spouse")]
ROLES_KN = ["ತಮ್ಮ ಆತ್ಮ", "ವೃತ್ತಿ ಮತ್ತು ಸಲಹೆಗಾರರು", "ಸಹೋದರ ಸಹೋದರಿಯರು", "ತಾಯಿ", "ಮಕ್ಕಳು", "ಬಂಧುಗಳು", "ಜೀವನ ಸಂಗಾತಿ"]
WORK = {
 "Sun": ("ಸಾರ್ವಜನಿಕ ಸೇವೆ, ಆಡಳಿತ ಮತ್ತು ರಾಜಕೀಯ ಕಾರ್ಯಗಳತ್ತ ಒಲವು", "a leaning to public service, administration and civic work"),
 "Venus": ("ಉನ್ನತ ಅಧಿಕಾರ ಅಥವಾ ಸಾರ್ವಜನಿಕ ಸ್ಥಾನ, ಸುಖ ಸೌಕರ್ಯದ ಜೀವನ", "a senior official or public position, and a comfortable life"),
 "Mars": ("ಲೋಹ, ಅಗ್ನಿ, ಔಷಧ ತಯಾರಿ ಮೊದಲಾದ ಬಿಸಿ ಅಥವಾ ತಾಂತ್ರಿಕ ಕೆಲಸ", "work with fire, metals, preparations or technical hands-on trades"),
 "Mercury": ("ವ್ಯಾಪಾರ, ಬಟ್ಟೆ ಅಥವಾ ಕಲೆಯ ತಯಾರಿ, ವ್ಯವಹಾರ ಜ್ಞಾನ", "trade, cloth or crafts, and skill in dealings"),
 "Jupiter": ("ವೇದ, ಧಾರ್ಮಿಕ ಕರ್ಮ, ಜ್ಞಾನ ಮತ್ತು ಬೋಧನೆ", "Vedic and religious rites, learning and teaching"),
 "Saturn": ("ತಮ್ಮ ಕ್ಷೇತ್ರದಲ್ಲಿ ಪ್ರಸಿದ್ಧಿ, ಶ್ರಮದಿಂದ ಬಂದ ಹೆಸರು", "fame in one's own line of work, earned by sustained effort")}
DEVA = {
 "Sun": ("ಶಿವ", "Shiva"), "Moon": ("ಗೌರಿ", "Gauri"), "Venus": ("ಲಕ್ಷ್ಮಿ", "Lakshmi"),
 "Mars": ("ಸ್ಕಂದ (ಷಣ್ಮುಖ)", "Skanda (Shanmukha)"), "Ketu": ("ಶಿವ", "Shiva")}
SPECIAL = {"Moon+Venus": ("ಪೂರ್ಣ ಚಂದ್ರ ಮತ್ತು ಶುಕ್ರ ಕೂಡಿದರೆ ಸುಖ ಸಂಪತ್ತು ಮತ್ತು ವಿದ್ಯೆಯಿಂದ ಜೀವನ",
                          "Moon with Venus: comfort, wealth and a living through education (when the Moon is full)")}


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    nm = lambda p: PKN[p] if kn else p
    rs = lambda s: (N.RASI_KN if kn else N.RASI_EN)[s]
    deg = {p: lons[p] % 30 for p in SEVEN}
    order = sorted(SEVEN, key=lambda p: -deg[p])
    karakas = [{"role": ROLES[k][1] if kn else ROLES[k][0], "meaning": ROLES_KN[k] if kn else ROLES[k][2],
                "planet": nm(p), "deg": round(deg[p], 2)} for k, p in enumerate(order)]
    ak = order[0]
    kam = CH.navamsa_rasi(lons[ak])
    nav = {p: CH.navamsa_rasi(lons[p]) for p in lons}
    with_ak = [p for p in SEVEN + ["Ketu"] if p != ak and nav.get(p) == kam]
    out = {"karakas": karakas, "atma": nm(ak), "karakamsa": rs(kam), "work": [], "deva": [], "notes": []}
    for p in with_ak:
        if p == "Moon":
            if "Venus" in with_ak:
                out["work"].append(SPECIAL["Moon+Venus"][i])
            continue
        if p in WORK and not (p == "Venus" and "Moon" in with_ak):
            out["work"].append("%s: %s" % (nm(p), WORK[p][i]))
    for p in with_ak + [ak]:
        if p in DEVA:
            out["deva"].append("%s: %s" % (nm(p), DEVA[p][i]))
    if "Mercury" in with_ak + [ak] and "Saturn" in with_ak + [ak] and (
            "Mercury" in with_ak or "Saturn" in with_ak):
        out["deva"].append("%s + %s: %s" % (nm("Mercury"), nm("Saturn"), "ವಿಷ್ಣು" if kn else "Vishnu"))
    # houses from Karakamsa, planets by navamsa sign
    def at(h):
        return [p for p in SEVEN if nav[p] == (kam + h - 1) % 12]
    mal = {"Sun", "Mars", "Saturn"}
    ben = {"Moon", "Mercury", "Jupiter", "Venus"}
    h3 = at(3)
    if any(p in mal for p in h3) and not any(p in ben for p in h3):
        out["notes"].append(("ಧೈರ್ಯ ಮತ್ತು ಸಾಹಸದ ಸ್ವಭಾವ", "A bold, courageous nature") [i])
    elif any(p in ben for p in h3) and not any(p in mal for p in h3):
        out["notes"].append(("ಎಚ್ಚರಿಕೆಯ, ಸಾವಧಾನದ ಸ್ವಭಾವ", "A careful, cautious nature")[i])
    if any(EXALT.get(p) == (kam + 3) % 12 for p in at(4)):
        out["notes"].append(("ಉತ್ತಮ ಮನೆ ಮತ್ತು ವಾಸಸ್ಥಳದ ಯೋಗ", "Promise of fine homes and a good dwelling")[i])
    h9 = at(9)
    if h9 and all(p in ben for p in h9):
        out["notes"].append(("ಸತ್ಯ, ಧರ್ಮ ಮತ್ತು ಹಿರಿಯರ ಬಗ್ಗೆ ಭಕ್ತಿಯ ಸ್ವಭಾವ", "A truthful, dharmic nature with respect for elders")[i])
    elif h9 and any(p in mal for p in h9):
        out["notes"].append(("ಸತ್ಯನಿಷ್ಠೆ ಮತ್ತು ಹಿರಿಯರ ಗೌರವವನ್ನು ಪ್ರಯತ್ನಪೂರ್ವಕ ಬೆಳೆಸಿಕೊಳ್ಳುವುದು ಒಳಿತು",
                             "Worth consciously nurturing honesty and respect for elders")[i])
    return out


# Rao, ch. 8: ten links between the karakas and the 5th lord, "together or aspecting each other".
PAIRS = [("AK", "AmK"), ("AK", "PK"), ("AK", "L5"), ("AK", "DK"), ("AmK", "PK"),
         ("AmK", "L5"), ("AmK", "DK"), ("PK", "L5"), ("PK", "DK"), ("L5", "DK")]
NAMES = {"AK": ("ಆತ್ಮಕಾರಕ", "Atmakaraka"), "AmK": ("ಅಮಾತ್ಯಕಾರಕ", "Amatyakaraka"), "PK": ("ಪುತ್ರಕಾರಕ", "Putrakaraka"),
         "DK": ("ದಾರಕಾರಕ", "Darakaraka"), "L5": ("5ನೇ ಅಧಿಪತಿ", "5th lord")}


def karaka_yogas(lons, lagna, lang="en"):
    from jaipada import aspects
    from dashaphala import LORD
    i = 0 if lang == "kn" else 1
    deg = {p: lons[p] % 30 for p in SEVEN}
    order = sorted(SEVEN, key=lambda p: -deg[p])
    who = {"AK": order[0], "AmK": order[1], "PK": order[4], "DK": order[6], "L5": LORD[(lagna + 4) % 12]}

    def links(sign_of):
        res = []
        for a, b in PAIRS:
            x, y = sign_of(who[a]), sign_of(who[b])
            if who[a] != who[b] and (x == y or aspects(x, y)):
                res.append((a, b))
        return res
    ras = links(lambda p: int(lons[p] // 30) % 12)
    nav = links(lambda p: CH.navamsa_rasi(lons[p]))
    lab = lambda pr: "%s + %s" % (NAMES[pr[0]][i], NAMES[pr[1]][i])
    out = {"rasi": [lab(p) for p in ras], "navamsa": [lab(p) for p in nav]}
    moon_venus = (int(lons["Moon"] // 30) % 12 == int(lons["Venus"] // 30) % 12
                  or aspects(int(lons["Venus"] // 30) % 12, int(lons["Moon"] // 30) % 12))
    out["moon_venus"] = moon_venus
    return out
