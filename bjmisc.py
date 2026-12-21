"""More yogas from Brihat Jataka (Varahamihira; English translation with notes by V. Subrahmanya Sastri).
Also from Kadri Srinivasa Sharma's Kannada edition: ch. 17 (the six Moon signs missing from the English text) and ch. 20
sl.1-2 (Karaka yoga). Its ch. 21 (Anishta yogas, harm to wife and children) is deliberately not used.
Ch. XIX sl.2-3: the Moon in a sign aspected by a planet (Leo, Virgo, Libra, Sagittarius, Capricorn, Aquarius; the
other signs are incomplete in the available text and are not encoded).
Ch. XXI sl.1: planets in their own signs, sl.4-5: malefics in the solar hora of odd signs and benefics in the lunar hora
of even signs, sl.8-10: a planet in its own trimsamsa.  Lines on death of a wife, disease and sexual conduct are left out.
Kingship is worded as authority. All are tendencies."""
import yogas as Y
from bala import OWN, MOOLA
from dashaphala import EXALT as EXSIGN
from dashaphala import KN as PKN

SRC = ("ಬೃಹಜ್ಜಾತಕ", "Brihat Jataka")
ASP = Y.ASPECT
MA = "authority or leadership"
MA_KN = "ಅಧಿಕಾರ ಅಥವಾ ನಾಯಕತ್ವ"
# Moon sign -> {planet: (kn, en)} ; "mal" = Saturn, Sun, Mars together
MOON = {
 4: {"Mercury": ("ಜ್ಯೋತಿಷ್ಯದಲ್ಲಿ ಪರಿಣತಿ", "skill in astrology"), "Jupiter": ("ಧನವಂತ", "wealthy"), "Venus": (MA_KN, MA),
     "Saturn": ("ಸೇವಾ ವೃತ್ತಿ (ಕ್ಷೌರ ಮೊದಲಾದವು)", "a service trade such as barbering"), "Sun": (MA_KN, MA), "Mars": (MA_KN, MA)},
 5: {"Mercury": (MA_KN, MA), "Jupiter": ("ಸೇನಾ ನಾಯಕತ್ವ", "leadership of forces"), "Venus": ("ಎಲ್ಲ ವಿಷಯಗಳಲ್ಲಿ ಕುಶಲ", "skilful in all matters"),
     "mal": ("ಸ್ತ್ರೀಯರ ಸೇವೆಯಿಂದ ಜೀವನ", "livelihood through serving women")},
 6: {"Mercury": (MA_KN, MA), "Jupiter": ("ಚಿನ್ನದ ಕೆಲಸ", "work in gold"), "Venus": ("ವ್ಯಾಪಾರಿ", "a trader"),
     "mal": ("ಕಠೋರ ಮತ್ತು ಕ್ರೂರ ಸ್ವಭಾವದ ಪ್ರವೃತ್ತಿ", "a harsh and cruel streak")},
 8: {"Mercury": ("ಬಂಧುಗಳ ರಕ್ಷಕ", "a protector of kinsmen"), "Jupiter": (MA_KN, MA), "Venus": ("ಅನೇಕರಿಗೆ ಆಧಾರ", "a support to many"),
     "mal": ("ಅಹಂಕಾರ ಮತ್ತು ಕುಟಿಲ ಸ್ವಭಾವದ ಪ್ರವೃತ್ತಿ", "a streak of arrogance and cunning")},
 9: {"Mercury": (MA_KN, MA), "Jupiter": (MA_KN, MA), "Venus": ("ವಿದ್ಯಾವಂತ", "learned"), "Saturn": ("ಧನವಂತ", "wealthy"),
     "Sun": ("ಧನದ ಕೊರತೆ", "lack of wealth"), "Mars": (MA_KN, MA)},
 10: {"Mercury": (MA_KN, MA), "Jupiter": ("ಅಧಿಕಾರಕ್ಕೆ ಸಮೀಪದ ಸ್ಥಾನ", "a standing close to authority"),
      "other": ("ಪರಸ್ತ್ರೀ ಆಸಕ್ತಿಯ ಪ್ರವೃತ್ತಿ", "a pull toward others' spouses")},
}
# Added from Kadri Srinivasa Sharma's Kannada edition (ch. 17, Drishtiphala): the six signs the English text lacked.
# A third item "c" puts the line under areas needing care. Lines on a spouse's or children's paternity, a body defect,
# and a washerman's trade are not used.
MOON.update({
 0: {"Mars": (MA_KN, MA), "Mercury": ("ವಿದ್ಯಾವಂತ", "learned"), "Jupiter": ("ಅಧಿಕಾರಕ್ಕೆ ಸಮಾನ ಸ್ಥಾನ", "a standing close to authority"),
     "Venus": ("ಸದ್ಗುಣಿ", "virtuous"), "Saturn": ("ಅಪ್ರಾಮಾಣಿಕ ಪ್ರವೃತ್ತಿ", "a streak of dishonesty", "c"),
     "Sun": ("ಧನದ ಕೊರತೆ", "lack of wealth", "c")},
 1: {"Mars": ("ಧನದ ಕೊರತೆ", "lack of wealth", "c"), "Mercury": ("ಅಪ್ರಾಮಾಣಿಕ ಪ್ರವೃತ್ತಿ", "a streak of dishonesty", "c"),
     "Jupiter": ("ಜನರಿಂದ ಮಾನ್ಯತೆ", "respected by people"), "Venus": (MA_KN, MA), "Saturn": ("ಧನವಂತ", "wealthy"),
     "Sun": ("ಇತರರ ಸೇವೆಯಲ್ಲಿ ಕೆಲಸ", "work in service to others")},
 2: {"Mars": ("ಕಬ್ಬಿಣದ ವ್ಯಾಪಾರ", "trade in iron"), "Mercury": (MA_KN, MA), "Jupiter": ("ವಿದ್ಯಾವಂತ", "learned"),
     "Venus": ("ನಿರ್ಭಯ", "fearless"), "Saturn": ("ನೇಯ್ಗೆಯ ಕೆಲಸ", "weaving work"), "Sun": ("ನಿರ್ಭಯ", "fearless")},
 3: {"Mars": ("ಯೋಧ ಸ್ವಭಾವ", "a warrior's nature"), "Mercury": ("ಕವಿ", "a poet"), "Jupiter": ("ಪ್ರಾಜ್ಞ", "wise"),
     "Venus": (MA_KN, MA), "Saturn": ("ಕಬ್ಬಿಣದ ವ್ಯಾಪಾರದಿಂದ ಜೀವನ", "livelihood from trade in iron"),
     "Sun": ("ಕಣ್ಣಿನ ಬಗ್ಗೆ ಕಾಳಜಿ", "care for the eyes", "c")},
 7: {"Mars": (MA_KN, MA), "Jupiter": ("ನಯಶೀಲ", "gentle and well-mannered"), "Sun": ("ಧನದ ಕೊರತೆ", "lack of wealth", "c")},
 11: {"Mercury": ("ಹಾಸ್ಯಪ್ರಿಯ", "fond of wit and humour"), "Jupiter": (MA_KN, MA), "Venus": ("ವಿದ್ಯಾವಂತ", "learned"),
      "mal": ("ನಡತೆಯಲ್ಲಿ ಸಂಯಮ ಅಗತ್ಯ", "restraint needed in conduct")},
})
# the English text lists the Sun's aspect on the Moon in Makara as lack of wealth: an area needing care
MOON[9]["Sun"] = ("ಧನದ ಕೊರತೆ", "lack of wealth", "c")
MOON_SRC = {0: ("XIX (Kannada ed. 17)", 1, "156"), 1: ("XIX (Kannada ed. 17)", 1, "156"), 2: ("XIX (Kannada ed. 17)", 1, "156"),
            3: ("XIX (Kannada ed. 17)", 1, "156"), 7: ("XIX (Kannada ed. 17)", 2, "157"), 11: ("XIX (Kannada ed. 17)", 3, "157")}
CARE_IN = ("mal", "other")
SOWN = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"]
TRI_OWN = {"Mars": (("ಉತ್ತಮ ಪತ್ನಿ, ಬಲ, ಆಭರಣ, ಉದಾರ ಸ್ವಭಾವ ಮತ್ತು ತೇಜಸ್ವಿ ರೂಪ; ಆತುರದ ಪ್ರವೃತ್ತಿ", "a good wife, strength, ornaments, a magnanimous nature and bright looks; a rash streak"), False),
           "Saturn": (("ಕ್ರೂರ ಸ್ವಭಾವ ಮತ್ತು ಪರಸ್ತ್ರೀ ಆಸಕ್ತಿಯ ಪ್ರವೃತ್ತಿ", "a cruel nature and a pull toward others' spouses"), True),
           "Jupiter": (("ಧನವಂತ, ಎಲ್ಲರ ಗೌರವ, ಶ್ರಮಶೀಲ ಮತ್ತು ಸಕಲ ಭೋಗ", "wealthy, respected by all, diligent and enjoying every comfort"), False),
           "Mercury": (("ಅತಿ ಬುದ್ಧಿವಂತ; ಸಂಗೀತ ಮತ್ತು ನೃತ್ಯ ಮೊದಲಾದ ಕಲೆಗಳಲ್ಲಿ ಕುಶಲ; ಕವಿ ಗುಣ; ವಾದದಲ್ಲಿ ಚತುರ; ಧೈರ್ಯ; ಕುಟಿಲತೆಯ ಪ್ರವೃತ್ತಿ", "very intelligent; skilled in fine arts such as music and dance; a poet's qualities; clever in debate; daring; a streak of cunning"), False),
           "Venus": (("ಅನೇಕ ಸಂತಾನ ಮತ್ತು ಉತ್ತಮ ಶರೀರ", "many children and a fine body"), False)}
JUP_H = [("ವಿದ್ಯಾವಂತ", "learned"), ("ಮಧುರ ಮಾತು", "sweet speech"), ("ಜಿಪುಣತನ", "stinginess"), ("ಸುಖಿ", "happy"),
         ("ಬುದ್ಧಿವಂತ", "intelligent"), ("ಶತ್ರುಗಳಿಲ್ಲದವನು", "without enemies"), ("ತಂದೆಯನ್ನು ಮೀರಿಸುವ ಗುಣಗಳು", "excels his father in qualities"),
         ("ಕೀಳು ನಡತೆಯ ಪ್ರವೃತ್ತಿ", "a lean to low conduct"), ("ಧರ್ಮಶೀಲ ಮತ್ತು ತತ್ತ್ವಜ್ಞಾನಿ", "devout and philosophical"), ("ಧನವಂತ", "wealthy"),
         ("ಹೆಚ್ಚು ಲಾಭ", "large gains"), ("ದುಷ್ಟ ಸ್ವಭಾವದ ಪ್ರವೃತ್ತಿ", "a lean to ill-will")]
JUP_CARE = {3, 8, 12}


def trimsamsa_lord(lon):
    s = int(lon // 30) % 12
    d = lon % 30
    odd = s % 2 == 0   # Mesha, Mithuna ... are odd signs
    cuts = [(5, "Mars"), (10, "Saturn"), (18, "Jupiter"), (25, "Mercury"), (30, "Venus")] if odd else \
           [(5, "Venus"), (12, "Mercury"), (20, "Jupiter"), (25, "Saturn"), (30, "Mars")]
    for c, p in cuts:
        if d < c:
            return p


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    ch = Y.Chart(lons, lagna)
    sg = ch.sign
    out = []

    def add(key, kind, title, good, care, ch_no, sl, page):
        txt = good
        if care:
            txt = (txt + " · " if txt else "") + (("ಗಮನಿಸಬೇಕಾದದ್ದು: " if kn else "Needing care: ") + care)
        out.append({"kind": kind, "key": key, "title": title[i], "text": txt,
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if kn else 'Ch.'} {str(ch_no).replace('Kannada ed.', 'ಕನ್ನಡ ಆವೃತ್ತಿ') if kn else ch_no}, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {page}"})

    # Ch. XIX: the Moon in a sign, aspected by planets
    tab = MOON.get(sg["Moon"])
    if tab:
        goods, cares = [], []
        for p in ("Mercury", "Jupiter", "Venus", "Saturn", "Sun", "Mars"):
            if not ch.aspects_house(p, ch.house["Moon"]):
                continue
            nm = PKN[p] if kn else p
            if p in tab:
                (cares if len(tab[p]) == 3 else goods).append(f"{nm}: {tab[p][i]}")
            elif "mal" in tab and p in ("Saturn", "Sun", "Mars"):
                cares.append(f"{nm}: {tab['mal'][i]}")
            elif "other" in tab and p != "Mercury" and p != "Jupiter":
                cares.append(f"{nm}: {tab['other'][i]}")
        if goods or cares:
            add("bj_moonasp", "raja", ("ಚಂದ್ರನ ಮೇಲೆ ಗ್ರಹ ದೃಷ್ಟಿ", "Planets aspecting the Moon"),
                "; ".join(goods), "; ".join(cares), *MOON_SRC.get(sg["Moon"], ("XIX", "2-3", "366-367")))

    # Kannada ed. ch. 20 (Prakirna) sl.1-2: planets that are strong (own, exalted or moolatrikona sign) and stand in the
    # angles from the Lagna support one another (karaka). Two or more are needed.
    def strong(p):
        if sg[p] in OWN[p] or sg[p] == EXSIGN[p]:
            return True
        m = MOOLA.get(p)
        return bool(m) and sg[p] == m[0] and m[1] <= lons[p] % 30 < m[2]
    kar = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
           if ch.house[p] in (1, 4, 7, 10) and strong(p)]
    if len(kar) >= 2:
        names = ", ".join(PKN[p] if kn else p for p in kar)
        add("bj_karaka", "raja", ("ಕಾರಕ ಯೋಗ", "Karaka yoga: planets that support one another"),
            (f"{names}: " + ("ಸ್ವಕ್ಷೇತ್ರ, ಉಚ್ಚ ಅಥವಾ ಮೂಲತ್ರಿಕೋಣದಲ್ಲಿ ಬಲಿಷ್ಠರಾಗಿ ಕೇಂದ್ರಗಳಲ್ಲಿದ್ದು ಪರಸ್ಪರ ಸಹಾಯಕರು; ಇವರ ದಶಾ-ಭುಕ್ತಿಗಳು ಹೆಚ್ಚು ಫಲದಾಯಕ"
                             if kn else "strong in their own, exalted or moolatrikona signs and standing in the angles, they support one another; "
                             "their dasha and bhukti periods are the more fruitful ones")), "", "XX (Kannada ed. 20)", "1-2", "169-170")

    # Ch. XXI sl.1: planets in own signs
    own = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn") if sg[p] in OWN[p]]
    n = len(own)
    if n >= 2:
        t = {2: ("ಕುಟುಂಬದ ಮುಖ್ಯಸ್ಥ", "the chief member of the family"), 3: ("ಬಂಧುಗಳಲ್ಲಿ ಗೌರವ", "respected among relatives"),
             4: ("ಧನವಂತ", "wealthy"), 5: ("ಸುಖಿ", "happy"), 6: ("ಸಕಲ ಸೌಕರ್ಯ", "enjoying every comfort"), 7: (MA_KN, MA)}[n]
        names = ", ".join(PKN[p] if kn else p for p in own)
        add("bj_ownsign", "raja", ("ಸ್ವರಾಶಿಯಲ್ಲಿ ಗ್ರಹಗಳು", "Planets in their own signs"),
            f"{n} ({names}): {t[i]}", "", "XXI", 1, 392)

    # Ch. XXI sl.4: all malefics in the solar hora of odd signs, all benefics in the lunar hora of even signs
    def first_half(p):
        return lons[p] % 30 < 15
    odd = lambda p: sg[p] % 2 == 0
    if all(odd(p) and first_half(p) for p in ("Sun", "Mars", "Saturn")):
        add("bj_hora_mal", "raja", ("ಸೂರ್ಯ ಹೋರೆಯಲ್ಲಿ ಪಾಪ ಗ್ರಹಗಳು", "Malefics in the solar hora"),
            "ಖ್ಯಾತಿ, ದೊಡ್ಡ ಕಾರ್ಯದಲ್ಲಿ ಶ್ರಮ, ಶಕ್ತಿ, ಧನ ಮತ್ತು ತೇಜಸ್ವಿ ರೂಪ" if kn else
            "fame, strenuous effort in a big undertaking, power, wealth and bright looks", "", "XXI", 4, 397)
    if all((not odd(p)) and first_half(p) for p in ("Mercury", "Jupiter", "Venus")):
        add("bj_hora_ben", "raja", ("ಚಂದ್ರ ಹೋರೆಯಲ್ಲಿ ಶುಭ ಗ್ರಹಗಳು", "Benefics in the lunar hora"),
            "ತೇಜಸ್ವಿ ರೂಪ, ಸುಖ, ಭಾಗ್ಯ, ಬುದ್ಧಿ ಮತ್ತು ಮಧುರ ಮಾತು" if kn else
            "brilliant looks, happiness, good fortune, intelligence and sweet speech", "", "XXI", 4, 397)

    # Ch. XXI sl.8-10: a planet in its own trimsamsa
    for p, (txt, care) in TRI_OWN.items():
        if trimsamsa_lord(lons[p]) == p:
            add(f"bj_tri_{p}", "care" if care else "raja", (f"{PKN[p] if kn else p} ಸ್ವ ತ್ರಿಂಶಾಂಶದಲ್ಲಿ", f"{p} in its own trimsamsa"),
                "" if care else txt[i], txt[i] if care else "", "XXI", "8-10", "401-403")
    return out


def jupiter_house(lons, lagna, lang="en"):
    """Ch. XX sl.7: Jupiter in each house from the Lagna."""
    kn = lang == "kn"
    i = 0 if kn else 1
    h = (int(lons["Jupiter"] // 30) % 12 - lagna) % 12 + 1
    t = JUP_H[h - 1]
    return {"house": h, "good": "" if h in JUP_CARE else t[i], "care": t[i] if h in JUP_CARE else "",
            "source": f"{'ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ' if kn else 'Brihat Jataka Ch.'} XX, {'ಶ್ಲೋ' if kn else 'sl.'} 7, {'ಪು.' if kn else 'p.'} 386"}
