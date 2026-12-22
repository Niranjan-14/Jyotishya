"""The nine states of a planet and what its dasha brings, from Sarvartha Chintamani (Venkatesha Sharma; J. N. Bhasin's
English translation, Ranjan Publications), the chapter on the ruling periods of the planets, sl.2-14.
Deepta (exalted), Swastha (own sign), Mudita (friend's sign), Shanta (a benefic's sign), Heena (debilitated),
Dukhita (enemy's sign), Vikala (with a malefic), Kopa (with the Sun).  Khala (defeated in a planetary war) needs the
planets' latitudes and is not used.  Lines on death of elders, prostitution and similar are left out; each result is
worded as a tendency or an area needing care."""
from dashaphala import LORD, EXALT, DEBIL, MOOLA, FRIEND

ST = {
 "deepta": ("ದೀಪ್ತ (ಉಚ್ಚ)", "Deepta (exalted)", "good",
   "ಅಧಿಕಾರ, ಉತ್ಸಾಹ, ಧೈರ್ಯ, ಸಂಪತ್ತು, ವಾಹನ, ಕುಟುಂಬ ಸುಖ, ಸ್ನೇಹಿತರು, ಗೌರವ, ವಿದ್ಯೆ ಮತ್ತು ಆಡಳಿತದ ಬೆಂಬಲ",
   "authority, zeal, courage, wealth, vehicles, family comfort, friends, honour, learning and the support of those in power"),
 "swastha": ("ಸ್ವಸ್ಥ (ಸ್ವಕ್ಷೇತ್ರ)", "Swastha (own sign)", "good",
   "ಉತ್ತಮ ಆರೋಗ್ಯ, ಸಂಪತ್ತು, ಆಡಳಿತದ ಬೆಂಬಲ, ಜ್ಞಾನ, ಕೀರ್ತಿ, ಪ್ರೀತಿ, ಭೂಮಿ, ಮಕ್ಕಳ ಸುಖ ಮತ್ತು ಸದಾಚಾರ",
   "good health, wealth, support of authorities, knowledge, fame, affection, land, comfort from children and good conduct"),
 "mudita": ("ಮುದಿತ (ಮಿತ್ರ ಕ್ಷೇತ್ರ)", "Mudita (friend's sign)", "good",
   "ವಸ್ತ್ರ, ಭೂಮಿ, ಸುಗಂಧ, ಮಕ್ಕಳು, ಸಂಪತ್ತು, ತಾಳ್ಮೆ, ಶಾಸ್ತ್ರ ಮತ್ತು ಸಂಗೀತ ಶ್ರವಣ, ದಾನ, ವಾಹನ ಮತ್ತು ಆಭರಣ",
   "clothes, land, fragrance, children, wealth, patience, hearing scriptures and music, charity, vehicles and ornaments"),
 "shanta": ("ಶಾಂತ (ಶುಭಗ್ರಹ ಕ್ಷೇತ್ರ)", "Shanta (a benefic's sign)", "good",
   "ಸುಖ, ತಾಳ್ಮೆ, ಭೂಮಿ, ಮಕ್ಕಳು, ಸಂಗಾತಿ, ವಾಹನ, ಜ್ಞಾನ, ವಿನೋದ, ಶಾಸ್ತ್ರ ಅಧ್ಯಯನ, ಸಂಪತ್ತು ಮತ್ತು ಆಡಳಿತದ ಕೃಪೆ",
   "comfort, patience, land, children, spouse, vehicles, learning, recreation, study of the texts, wealth and favour from those in power"),
 "heena": ("ಹೀನ (ನೀಚ)", "Heena (debilitated)", "care",
   "ಜೀವನೋಪಾಯದ ಕಷ್ಟ, ಜನರ ಬೆಂಬಲದ ಕೊರತೆ ಮತ್ತು ಆರೋಗ್ಯದ ಕಡೆ ಗಮನ",
   "livelihood strain, lack of people's support and health"),
 "dukhita": ("ದುಃಖಿತ (ಶತ್ರು ಕ್ಷೇತ್ರ)", "Dukhita (enemy's sign)", "care",
   "ಮನಸ್ಸಿನ ದುಃಖ, ದೂರ ಪ್ರಯಾಣ, ಬಂಧು-ಮಿತ್ರರೊಂದಿಗೆ ಭಿನ್ನಾಭಿಪ್ರಾಯ, ಮತ್ತು ಕಳ್ಳತನ ಹಾಗೂ ವಂಚನೆಯಿಂದ ರಕ್ಷಣೆ",
   "mental distress, long travel, differences with relatives and friends, and protection against theft and cheating"),
 "vikala": ("ವಿಕಲ (ಪಾಪಗ್ರಹ ಸಂಗ)", "Vikala (with a malefic)", "care",
   "ದೇಹಾರೋಗ್ಯ, ಮಾನಸಿಕ ಚಿಂತೆ, ಸಂಗಾತಿ, ಮಕ್ಕಳು, ವಾಹನ ಮತ್ತು ವಸ್ತ್ರದ ವಿಷಯದಲ್ಲಿ ಜಾಗರೂಕತೆ, ಹಾಗೂ ಕಳ್ಳತನದಿಂದ ರಕ್ಷಣೆ",
   "bodily health, mental worry, care over spouse, children, vehicles and clothes, and protection against theft"),
 "kopa": ("ಕೋಪ (ಸೂರ್ಯನ ಸಂಗ)", "Kopa (with the Sun)", "care",
   "ವಿದ್ಯೆ, ಗೌರವ, ಸಂಪತ್ತು ಮತ್ತು ಭೂಮಿಯ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ; ಅನ್ಯಾಯದ ಮಾರ್ಗದ ಲಾಭ ಮತ್ತು ದುರಾಚಾರದಿಂದ ದೂರವಿರಿ",
   "learning, honour, wealth and land; keep away from unfair gains and wrong conduct"),
}
BENEFIC_OWNERS = {"Moon", "Mercury", "Jupiter", "Venus"}
MALEFICS = ("Mars", "Saturn", "Rahu", "Ketu")


def states(p, lons):
    """Return the Sarvartha state keys for a planet (Sun..Saturn); [] for Rahu and Ketu."""
    if p not in EXALT:
        return []
    sign = int(lons[p] // 30) % 12
    deg = lons[p] % 30
    out = []
    m = MOOLA.get(p)
    if sign == EXALT[p]:
        out.append("deepta")
    elif sign == DEBIL[p]:
        out.append("heena")
    elif LORD[sign] == p or (m and m[0] == sign and m[1] <= deg < m[2]):
        out.append("swastha")
    else:
        f, e = FRIEND[p]
        o = LORD[sign]
        if o in f:
            out.append("mudita")
        elif o in e:
            out.append("dukhita")
        elif o in BENEFIC_OWNERS:
            out.append("shanta")
    same = {q for q in lons if q != p and int(lons[q] // 30) % 12 == sign}
    if p != "Sun" and "Sun" in same:
        out.append("kopa")
    if same & set(MALEFICS) and "kopa" not in out:
        out.append("vikala")
    return out


def entries(p, lons, lang="en"):
    """[(tone, text)] ready to append to a planet's dasha reading."""
    i = 0 if lang == "kn" else 1
    res = []
    for k in states(p, lons):
        s = ST[k]
        if lang == "kn":
            t = f"{s[0]}: ದಶಾ ಕಾಲದಲ್ಲಿ {s[3]}" + (" ಸಾಧ್ಯತೆ." if s[2] == "good" else ".")
        else:
            t = f"{s[1]}: in its period, " + (f"a tendency towards {s[4]}." if s[2] == "good" else f"an area needing care: {s[4]}.")
        res.append((s[2], t))
    return res
