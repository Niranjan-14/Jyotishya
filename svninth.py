"""Saravali (Kalyana Varma; R. Santhanam, Vol. 2), ch. 32 "Ninth house" (fortune).
sl.2: the 9th is counted from the stronger of the Lagna and the Moon.  sl.4: the 9th lord in or aspecting the 9th -> fortune in
one's own land.  sl.5: a strong planet on the 9th from the 3rd (all planets), or Jupiter from the Lagna or 5th.  sl.6-22: Jupiter in
the 9th, with one or two aspecting planets.  sl.23: Jupiter in the 9th aspected by the 9th lord.  sl.25-29: a strong benefic,
a weak or malefic planet, a malefic that owns the 9th, an exalted planet in the 9th.  sl.30-110: planets together in the 9th.
sl.111: three or more planets with neither Mercury nor Jupiter.
Results are re-worded as tendencies; the lines on early loss of a parent, short life, eunuchs, illegitimacy, adultery, virgins and
the like are deliberately left out.  A group is matched exactly (all and only those planets in the 9th)."""
import yogas as Y
from dashaphala import KN as PKN, DEBIL, EXALT, COMBUST, LORD
import names

SRC = ("ಸಾರಾವಳಿ ಅಧ್ಯಾಯ ೩೨", "Saravali Ch. 32")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
ORD = {p: i for i, p in enumerate(SEVEN)}
BEN = ("Mercury", "Jupiter", "Venus")
# token -> (kn, en)
T = {
 "wealth": ("ಧನ", "wealth"), "fame": ("ಕೀರ್ತಿ", "fame"), "learn": ("ವಿದ್ಯೆ", "learning"), "courage": ("ಧೈರ್ಯ", "courage"),
 "fort": ("ಭಾಗ್ಯ", "good fortune"), "ruler": ("ಅರಸನ ಗೌರವ", "favour of those in power"), "speech": ("ವಾಕ್ಚತುರತೆ", "eloquence"),
 "skill": ("ಕುಶಲತೆ", "skill"), "virtue": ("ಸದ್ಗುಣ", "virtue"), "comfort": ("ಸುಖ", "comfort"), "foreign": ("ಪರಸ್ಥಳ ವಾಸ", "life away from home"),
 "lead": ("ನಾಯಕತ್ವ", "leadership"), "friends": ("ಮಿತ್ರರು", "friends"), "conv": ("ವಾಹನ", "conveyances"), "gold": ("ಚಿನ್ನ-ರತ್ನ", "gold and gems"),
 "scripture": ("ಶಾಸ್ತ್ರ ಜ್ಞಾನ", "knowledge of the shastras"), "word": ("ಮಾತಿಗೆ ನಿಷ್ಠೆ", "keeping one's word"), "look": ("ಆಕರ್ಷಕ ರೂಪ", "a pleasing appearance"),
 "splendour": ("ತೇಜಸ್ಸು", "splendour"), "king": ("ಅರಸನಂತಹ ಸ್ಥಾನ", "a ruler-like standing"), "inherit": ("ಪಿತ್ರಾರ್ಜಿತ ಧನ", "inherited wealth"),
 "arts": ("ಕಲೆಗಳಲ್ಲಿ ಪರಿಣತಿ", "skill in the arts"), "scent": ("ಸುಗಂಧ-ಮಾಲೆ-ಆಭರಣ", "scents, garlands and ornaments"), "grain": ("ಧಾನ್ಯ ಸಮೃದ್ಧಿ", "grain and plenty"),
 "elders": ("ಹಿರಿಯರು ಮತ್ತು ದೇವತೆಗಳಲ್ಲಿ ಗೌರವ", "respect for elders and the divine"), "family": ("ಬಂಧುಗಳ ಬೆಂಬಲ", "support of relatives"), "long": ("ದೃಢತೆ", "steadiness"),
 "senses": ("ಇಂದ್ರಿಯ ಜಯ", "self-control"), "policy": ("ನೀತಿ ಶಾಸ್ತ್ರ ಜ್ಞಾನ", "knowledge of policy"), "calm": ("ಶಾಂತ ಸ್ವಭಾವ", "a calm nature"),
 "minister": ("ಮಂತ್ರಿ ಸ್ಥಾನ", "a minister's post"), "army": ("ಸೇನಾಧಿಪತ್ಯ", "command of forces"), "prop": ("ಸ್ಥಿರ ಆಸ್ತಿ", "landed property"), "cattle": ("ಪಶು ಸಂಪತ್ತು", "livestock"),
 "worship": ("ದೇವ ಮತ್ತು ಪಿತೃ ಭಕ್ತಿ", "devotion to the divine and the father"), "wife": ("ಉತ್ತಮ ಪತ್ನಿ", "a good spouse"), "poetry": ("ಕಾವ್ಯ ಪ್ರತಿಭೆ", "poetic gift"),
 "honour": ("ಗೌರವ", "honour"), "crafts": ("ಕರಕುಶಲ", "craftsmanship"), "modest": ("ವಿನಯ", "modesty"), "sweet": ("ಮೃದು ಮಾತು", "gentle speech"),
 "pleasure": ("ಭೋಗ", "pleasures"), "food": ("ಆಹಾರ-ಪಾನೀಯ ಸಮೃದ್ಧಿ", "plenty of food and drink"), "foes": ("ಶತ್ರು ಜಯ", "victory over rivals"),
 "bold": ("ಸಾಹಸ", "daring"), "diligent": ("ಶ್ರಮಶೀಲತೆ", "diligence"), "truth": ("ಸತ್ಯನಿಷ್ಠೆ", "truthfulness"), "penance": ("ತಪಸ್ಸು-ವೈರಾಗ್ಯ ಪ್ರವೃತ್ತಿ", "a bent for austerity"),
 "charity": ("ದಾನಶೀಲತೆ", "charity"), "preceptor": ("ಗುರು ಸ್ಥಾನ", "the standing of a teacher"), "descent": ("ವಂಶದ ಗೌರವ", "credit to one's family"),
 # care tokens
 "c_quarrel": ("ಜಗಳದ ಪ್ರವೃತ್ತಿ", "a lean to quarrels"), "c_eye": ("ಕಣ್ಣಿನ ಆರೈಕೆ ಅಗತ್ಯ", "the eyes need care"), "c_health": ("ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಗಮನ ಬೇಕು", "health needs attention"),
 "c_enemy": ("ಶತ್ರುಗಳು ಹೆಚ್ಚುವ ಪ್ರವೃತ್ತಿ", "a lean to many rivals"), "c_harsh": ("ಕಠಿಣ ಸ್ವಭಾವ", "a harsh streak"), "c_wealth": ("ಧನ ನಷ್ಟದ ಪ್ರವೃತ್ತಿ", "a lean to losing wealth"),
 "c_poor": ("ಧನ-ಸುಖ ಕಡಿಮೆ", "less wealth and comfort"), "c_alone": ("ಸ್ವಂತ ಜನರಿಂದ ದೂರ", "distance from one's own people"), "c_conduct": ("ನಡತೆಯಲ್ಲಿ ಎಚ್ಚರ ಬೇಕು", "conduct needs care"),
 "c_lies": ("ಸುಳ್ಳು ಹೇಳುವ ಪ್ರವೃತ್ತಿ", "a lean to untruth"), "c_unsteady": ("ಅಸ್ಥಿರ ಸಹವಾಸ", "unsteady company"), "c_wound": ("ದೇಹಕ್ಕೆ ಗಾಯದ ಪ್ರವೃತ್ತಿ", "a lean to bodily injury"),
 "c_envy": ("ಅಸೂಯೆ", "envy"), "c_cheat": ("ಇತರರನ್ನು ವಂಚಿಸುವ ಪ್ರವೃತ್ತಿ", "a lean to cunning"), "c_gloom": ("ವಿಷಾದ ಭಾವ", "a gloomy mood"), "c_dirty": ("ಶುಚಿತ್ವಕ್ಕೆ ಗಮನ ಬೇಕು", "tidiness needs attention"),
 "c_cruel": ("ಕ್ರೌರ್ಯ", "cruelty"), "c_other": ("ಇತರರ ಸ್ತ್ರೀ/ಪುರುಷರ ಕಡೆ ಒಲವು", "a wandering eye"), "c_serve": ("ಇತರರ ಸೇವಕ ಸ್ಥಿತಿ", "serving others"),
 "c_spite": ("ದ್ವೇಷ ಭಾವ", "spite"), "c_hard": ("ಕಠಿಣ ಹೃದಯ", "a hard heart"), "c_feel": ("ಭಾವನಾತ್ಮಕ ತೀವ್ರತೆ", "emotional intensity"),
}
# group of planets in the 9th -> (good tokens, care tokens), exact match.  Sl. 30-51 pairs, 52-82 triples, 83-110 fours.
G = {
 ("Sun", "Moon"): ("wealth fort", "c_eye c_quarrel"),
 ("Sun", "Mars"): ("courage ruler skill", "c_quarrel c_harsh"),
 ("Sun", "Mercury"): ("skill", "c_enemy c_health"),
 ("Sun", "Jupiter"): ("wealth inherit courage virtue", ""),
 ("Sun", "Venus"): ("scent", "c_health"),
 ("Sun", "Saturn"): ("wealth", "c_eye c_quarrel"),
 ("Moon", "Mars"): ("wealth", "c_wound c_health"),
 ("Moon", "Mercury"): ("scripture learn speech fame", ""),
 ("Moon", "Jupiter"): ("fort wealth comfort courage", ""),
 ("Moon", "Venus"): ("wealth", "c_health"),
 ("Moon", "Saturn"): ("", "c_conduct"),
 ("Mars", "Mercury"): ("lead pleasure scripture fort", "c_feel"),
 ("Mars", "Jupiter"): ("wealth grain honour", "c_health c_wound"),
 ("Mars", "Venus"): ("", "foreign c_quarrel c_cruel c_lies"),
 ("Mars", "Saturn"): ("", "c_conduct c_poor c_alone"),
 ("Mercury", "Jupiter"): ("scripture learn wealth sweet crafts", ""),
 ("Mercury", "Venus"): ("fame learn courage fort speech", ""),
 ("Mercury", "Saturn"): ("wealth family skill", "c_health c_envy"),
 ("Jupiter", "Venus"): ("lead speech comfort wealth", ""),
 ("Jupiter", "Saturn"): ("wealth gold honour", "c_health c_alone"),
 ("Sun", "Moon", "Mars"): ("", "c_harsh c_conduct"),
 ("Sun", "Moon", "Jupiter"): ("conv wealth virtue", ""),
 ("Sun", "Moon", "Venus"): ("ruler policy speech", "c_wealth c_quarrel"),
 ("Sun", "Moon", "Saturn"): ("", "c_cruel c_serve c_spite"),
 ("Sun", "Mars", "Mercury"): ("speech", "c_quarrel c_hard foreign"),
 ("Sun", "Mars", "Jupiter"): ("diligent worship wife", ""),
 ("Sun", "Mars", "Venus"): ("descent", "c_quarrel"),
 ("Sun", "Mars", "Saturn"): ("courage", "c_lies c_cruel c_spite"),
 ("Sun", "Mercury", "Jupiter"): ("fort wealth comfort ruler look", ""),
 ("Sun", "Mercury", "Venus"): ("splendour foes king wealth", ""),
 ("Sun", "Mercury", "Saturn"): ("skill", "foreign c_lies c_conduct"),
 ("Sun", "Jupiter", "Venus"): ("learn splendour", ""),
 ("Sun", "Jupiter", "Saturn"): ("courage king wealth virtue", ""),
 ("Sun", "Venus", "Saturn"): ("", "c_dirty c_poor"),
 ("Moon", "Mars", "Mercury"): ("wealth gold", ""),
 ("Moon", "Mars", "Jupiter"): ("senses learn elders wealth", ""),
 ("Moon", "Mars", "Venus"): ("", "c_wound"),
 ("Moon", "Mercury", "Jupiter"): ("descent preceptor friends king", ""),
 ("Moon", "Mercury", "Venus"): ("pleasure honour friends calm", ""),
 ("Moon", "Mercury", "Saturn"): ("courage", "c_conduct c_dirty c_poor"),
 ("Moon", "Jupiter", "Venus"): ("king", ""),
 ("Moon", "Jupiter", "Saturn"): ("sweet truth virtue fame skill", ""),
 ("Moon", "Venus", "Saturn"): ("fame", ""),
 ("Mars", "Mercury", "Jupiter"): ("splendour learn word fame lead", ""),
 ("Mars", "Mercury", "Venus"): ("lead honour", "c_harsh"),
 ("Mars", "Mercury", "Saturn"): ("", "c_cheat c_gloom"),
 ("Mercury", "Jupiter", "Venus"): ("virtue fame learn", ""),
 ("Mercury", "Venus", "Saturn"): ("learn splendour speech", ""),
 ("Jupiter", "Venus", "Saturn"): ("food wealth fort", ""),
 ("Sun", "Moon", "Mars", "Mercury"): ("wealth learn fort ruler", ""),
 ("Sun", "Moon", "Venus", "Mars"): ("", "c_cheat"),
 ("Sun", "Moon", "Mercury", "Jupiter"): ("long honour", ""),
 ("Sun", "Moon", "Venus", "Mercury"): ("wealth virtue speech calm", ""),
 ("Sun", "Moon", "Mercury", "Saturn"): ("wealth splendour king cattle", ""),
 ("Sun", "Mercury", "Jupiter", "Venus"): ("worship wife", ""),
 ("Sun", "Mars", "Mercury", "Venus"): ("look bold", "c_hard c_poor"),
 ("Sun", "Mars", "Mercury", "Saturn"): ("", "c_other c_wealth"),
 ("Sun", "Mars", "Jupiter", "Saturn"): ("diligent", "c_poor"),
 ("Sun", "Mercury", "Jupiter", "Saturn"): ("", "c_poor c_conduct"),
 ("Sun", "Mercury", "Venus", "Saturn"): ("fort wealth truth", ""),
 ("Sun", "Jupiter", "Venus", "Saturn"): ("truth speech elders", ""),
 ("Moon", "Mars", "Mercury", "Venus"): ("penance fame speech charity", ""),
 ("Moon", "Mars", "Mercury", "Saturn"): ("", "c_poor c_cheat"),
 ("Moon", "Mars", "Venus", "Saturn"): ("fame learn wealth lead", ""),
 ("Moon", "Mars", "Jupiter", "Saturn"): ("fort", "c_quarrel"),
 ("Moon", "Mercury", "Jupiter", "Venus"): ("wealth virtue arts fame", ""),
 ("Moon", "Mercury", "Jupiter", "Saturn"): ("policy", ""),
 ("Moon", "Mercury", "Venus", "Saturn"): ("fort", "c_harsh"),
 ("Moon", "Jupiter", "Venus", "Saturn"): ("", "c_cheat c_harsh"),
 ("Mars", "Mercury", "Jupiter", "Saturn"): ("foes courage", ""),
 ("Mars", "Mercury", "Venus", "Saturn"): ("virtue wealth", ""),
 ("Mars", "Jupiter", "Venus", "Saturn"): ("", "c_poor c_hard"),
}
# 9th planet with a single aspect / pair of aspects on Jupiter in the 9th (sl.6-22)
JA1 = {"Sun": "king", "Moon": "splendour pleasure", "Mars": "gold", "Mercury": "wealth", "Venus": "cattle conv wealth", "Saturn": "prop cattle"}
JA2 = {("Sun", "Mars"): "king gold courage conv", ("Sun", "Moon"): "wealth honour fame king", ("Sun", "Mercury"): "splendour fort wife poetry",
       ("Sun", "Venus"): "pleasure cattle", ("Sun", "Saturn"): "lead fame learn virtue wealth",
       ("Mars", "Moon"): "army minister comfort", ("Mercury", "Moon"): "comfort pleasure splendour learn",
       ("Mars", "Mercury"): "learn virtue word look", ("Mars", "Venus"): "wealth learn skill foreign", ("Mercury", "Venus"): "virtue learn fort word look crafts",
       ("Mercury", "Saturn"): "fort learn speech courage modest"}


def _fmt(tokens, i):
    return ", ".join(T[t][i] for t in tokens.split())


def compute(lons, lagna, shad_rows, lang="en"):
    i = 0 if lang == "kn" else 1
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    lagna_lord = LORD[lagna]
    use_moon = ratio.get("Moon", 0) > ratio.get(lagna_lord, 0)
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    base = sg["Moon"] if use_moon else lagna
    ch = Y.Chart(lons, base)
    src = lambda sl: f"{SRC[i]}, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}"
    frm = ("ಚಂದ್ರನಿಂದ" if use_moon else "ಲಗ್ನದಿಂದ") if i == 0 else ("from the Moon" if use_moon else "from the Lagna")
    sign9 = (base + 8) % 12
    base_t = f"೯ನೇ ಭಾವ {names.RASI_KN[sign9]} ({frm})" if i == 0 else f"9th house {names.RASI_EN[sign9]} ({frm})"
    out = []

    def add(kind, key, title, text, sl):
        out.append({"kind": kind, "key": key, "title": title, "text": text, "source": src(sl)})
    occ = [p for p in ch.occ(9) if p in SEVEN]
    lord9 = ch.lord(9)
    # sl.4: the 9th lord in or aspecting the 9th
    if lord9 in occ or ch.aspects_house(lord9, 9):
        add("raja", "sv32_4", base_t, ("ಭಾಗ್ಯ ತನ್ನ ಊರು ಅಥವಾ ದೇಶದಲ್ಲಿಯೇ ಅರಳುವ ಪ್ರವೃತ್ತಿ (೯ನೇ ಅಧಿಪತಿಯ ಸಂಬಂಧದಿಂದ)" if i == 0 else "fortune tends to bloom in one's own land, as the 9th lord relates to the 9th"), "4")
    elif occ or any(ch.aspects_house(p, 9) for p in SEVEN):
        add("raja", "sv32_4b", base_t, ("ಭಾಗ್ಯ ಪರಸ್ಥಳದಲ್ಲಿ ಅರಳುವ ಪ್ರವೃತ್ತಿ (೯ನೇ ಅಧಿಪತಿ ಅಲ್ಲದ ಗ್ರಹದ ಸಂಬಂಧ)" if i == 0 else "fortune tends to come away from home, as other planets relate to the 9th"), "4")
    # sl.5
    s5 = [p for p in SEVEN if ch.house[p] == 3 and ratio.get(p, 0) >= 1]
    if ratio.get("Jupiter", 0) >= 1 and ch.house["Jupiter"] in (1, 5):
        s5.append("Jupiter")
    if s5:
        add("raja", "sv32_5", base_t, (f"ಬಲವಾದ {', '.join(pn(p) for p in s5)} ೯ನೇ ಭಾವವನ್ನು ಪೂರ್ಣ ದೃಷ್ಟಿಯಿಂದ ನೋಡುತ್ತಾನೆ — ಭಾಗ್ಯ ವೃದ್ಧಿ" if i == 0 else f"strong {', '.join(pn(p) for p in s5)} aspects the 9th in full: a rise in fortune"), "5")
    # sl.6-23: Jupiter in the 9th
    if "Jupiter" in occ:
        asp = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Venus", "Saturn") if ch.aspects_house(p, 9) and p not in occ]
        add("raja", "sv32_6", base_t, ("ಗುರು ೯ನೇ ಭಾವದಲ್ಲಿ: ಮಂತ್ರಿ ಸ್ಥಾನದ ಗೌರವ" if i == 0 else "Jupiter in the 9th: the standing of a minister"), "6")
        res = None
        if len(asp) == 1 and asp[0] in JA1:
            res, sl = JA1[asp[0]], "6"
        elif len(asp) == 2:
            k = tuple(sorted(asp, key=lambda p: ORD[p]))
            for kk, v in JA2.items():
                if set(kk) == set(asp):
                    res, sl = v, "8-22"
        if res:
            add("raja", "sv32_ja", (", ".join(pn(p) for p in asp) + (" ದೃಷ್ಟಿ" if i == 0 else " aspecting Jupiter in the 9th")), _fmt(res, i), sl)
        if lord9 != "Jupiter" and ch.aspects_house(lord9, 9):
            add("raja", "sv32_23", base_t, ("ಗುರು ೯ನೇ ಭಾವದಲ್ಲಿ ಮತ್ತು ೯ನೇ ಅಧಿಪತಿಯ ದೃಷ್ಟಿ: ಅರಸನಂತಹ ಸ್ಥಾನ" if i == 0 else "Jupiter in the 9th aspected by its lord: a ruler-like standing"), "23")
    # sl.25-29: single planets
    for p in occ:
        if p in BEN and ratio.get(p, 0) >= 1 and len(occ) == 1:
            add("raja", f"sv32_25_{p}", f"{pn(p)} — " + base_t, ("ಬಲವಾದ ಶುಭ ಗ್ರಹ ೯ನೇ ಭಾವದಲ್ಲಿ: ಧನ, ಧಾನ್ಯ, ಧರ್ಮ ಬುದ್ಧಿ ಮತ್ತು ವೃದ್ಧಿ" if i == 0 else "a strong benefic in the 9th: wealth, grain, righteousness and growth"), "25")
        weak = sg[p] == DEBIL[p] or (p in COMBUST and abs(((lons[p] - lons["Sun"] + 180) % 360) - 180) < COMBUST[p]) or p in ("Sun", "Mars", "Saturn")
        if weak and p != lord9 and not any(ch.aspects_house(b, 9) for b in BEN if b != p):
            add("care", f"sv32_26_{p}", f"{pn(p)} — " + base_t, ("೯ನೇ ಭಾವದಲ್ಲಿ ದುರ್ಬಲ ಅಥವಾ ಕ್ರೂರ ಗ್ರಹ, ಶುಭ ದೃಷ್ಟಿ ಇಲ್ಲ: ಧನ ಮತ್ತು ಕೀರ್ತಿಯಲ್ಲಿ ಹಿನ್ನಡೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ" if i == 0 else "a weak or malefic planet in the 9th with no benefic aspect: a lean to less wealth and fame"), "26")
        if p in ("Sun", "Mars", "Saturn") and p == lord9:
            add("raja", f"sv32_27_{p}", f"{pn(p)} — " + base_t, ("೯ನೇ ಅಧಿಪತಿಯೇ ಆದ ಕ್ರೂರ ಗ್ರಹ ಅಲ್ಲಿದ್ದರೆ ಶುಭ" if i == 0 else "a malefic that owns the 9th and sits there is auspicious"), "27")
        if sg[p] == EXALT[p]:
            asp_b = any(ch.aspects_house(b, 9) for b in BEN if b != p)
            add("raja", f"sv32_29_{p}", f"{pn(p)} — " + base_t, (("ಉಚ್ಚ ಗ್ರಹ ೯ನೇ ಭಾವದಲ್ಲಿ: ಧನ, ಚಿನ್ನ" + ("; ಶುಭ ದೃಷ್ಟಿಯಿದ್ದರೆ ಶ್ರೇಷ್ಠ ಸ್ಥಾನ ಮತ್ತು ಕೀರ್ತಿ" if asp_b else "")) if i == 0 else ("an exalted planet in the 9th: wealth and gold" + ("; with a benefic aspect, a high standing and great fame" if asp_b else ""))), "29")
    # sl.30-110: exact group
    key = tuple(sorted(occ, key=lambda p: ORD[p]))
    if 2 <= len(key) <= 4:
        for k, (g, c) in G.items():
            if set(k) == set(key):
                sl = "30-51" if len(key) == 2 else "52-82" if len(key) == 3 else "83-110"
                ttl = " + ".join(pn(p) for p in key) + (" ೯ನೇ ಭಾವದಲ್ಲಿ" if i == 0 else " in the 9th")
                if g:
                    add("raja", "sv32_g_" + "".join(p[:2] for p in key), ttl, _fmt(g, i), sl)
                if c:
                    add("care", "sv32_g_" + "".join(p[:2] for p in key) + "c", ttl, _fmt(c, i) + (" — ಎಚ್ಚರ" if i == 0 else ""), sl)
                break
    # sl.111
    if len(occ) >= 3 and "Mercury" not in occ and "Jupiter" not in occ:
        add("care", "sv32_111", base_t, ("ಬುಧ ಅಥವಾ ಗುರು ಇಲ್ಲದೆ ಮೂರು ಅಥವಾ ಹೆಚ್ಚು ಗ್ರಹಗಳು ೯ನೇ ಭಾವದಲ್ಲಿ: ಆರೋಗ್ಯ, ಬಂಧುಗಳು ಮತ್ತು ಸ್ಥಿರತೆಗೆ ಗಮನ ಬೇಕು" if i == 0 else "three or more planets in the 9th without Mercury or Jupiter: health, relatives and steadiness need attention"), "111")
    return out
