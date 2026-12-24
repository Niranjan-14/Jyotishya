"""Complete Kundali Milan report: profiles, per-koota explanation, doshas and parihara, overall summary.
Every text exists in Kannada and English. Scores come from match.py; this module explains them."""
import astro as A
import names as N
import match as M
import gunagrid
import chart as C

K = {  # simple Kannada labels
    "varna": {4: "ಬ್ರಾಹ್ಮಣ", 3: "ಕ್ಷತ್ರಿಯ", 2: "ವೈಶ್ಯ", 1: "ಶೂದ್ರ"},
    "vashya": ["ಚತುಷ್ಪಾದ", "ಮಾನವ", "ಜಲಚರ", "ವನಚರ", "ಕೀಟ"],
    "yoni": ["ಅಶ್ವ", "ಗಜ", "ಮೇಷ", "ಸರ್ಪ", "ಶ್ವಾನ", "ಮಾರ್ಜಾಲ", "ಮೂಷಕ", "ಗೋ", "ಮಹಿಷ", "ವ್ಯಾಘ್ರ", "ಮೃಗ", "ವಾನರ", "ಮುಂಗುಸಿ", "ಸಿಂಹ"],
    "gana": ["ದೇವ", "ಮನುಷ್ಯ", "ರಾಕ್ಷಸ"],
    "nadi": ["ಆದಿ", "ಮಧ್ಯ", "ಅಂತ್ಯ"],
    "rajju": ["ಪಾದ", "ಕಟಿ", "ನಾಭಿ (ಉದರ)", "ಕಂಠ", "ಶಿರ"],
    "tara": {1: "ಜನ್ಮ", 2: "ಸಂಪತ್", 3: "ವಿಪತ್", 4: "ಕ್ಷೇಮ", 5: "ಪ್ರತ್ಯರಿ", 6: "ಸಾಧಕ", 7: "ವಧ", 8: "ಮೈತ್ರ", 0: "ಪರಮಮೈತ್ರ"},
}
E = {
    "varna": {4: "Brahmin", 3: "Kshatriya", 2: "Vaishya", 1: "Shudra"},
    "vashya": M.VASHYA_NAME, "yoni": M.YONI_ANIMALS, "gana": M.GANA_NAME, "nadi": ["Adi", "Madhya", "Antya"],
    "rajju": ["Pada (foot)", "Kati (waist)", "Nabhi (navel)", "Kantha (neck)", "Siro (head)"],
    "tara": {1: "Janma", 2: "Sampat", 3: "Vipat", 4: "Kshema", 5: "Pratyari", 6: "Sadhaka", 7: "Vadha", 8: "Maitra", 0: "Paramamitra"},
}
RAJJU_EFFECT = [("ಪಾದ ರಜ್ಜು ಒಂದೇ: ಅಲೆದಾಟ, ಸ್ಥಿರತೆಯ ಕೊರತೆ", "Same Pada rajju: wandering, lack of stability"),
                ("ಕಟಿ ರಜ್ಜು ಒಂದೇ: ಆರ್ಥಿಕ ತೊಂದರೆ", "Same Kati rajju: financial strain"),
                ("ನಾಭಿ ರಜ್ಜು ಒಂದೇ: ಸಂತಾನ ಸಂಬಂಧಿ ತೊಂದರೆ", "Same Nabhi rajju: trouble regarding children"),
                ("ಕಂಠ ರಜ್ಜು ಒಂದೇ: ವಧುವಿಗೆ ಹಾನಿ", "Same Kantha rajju: harm to the bride"),
                ("ಶಿರ ರಜ್ಜು ಒಂದೇ: ವರನಿಗೆ ಹಾನಿ", "Same Siro rajju: harm to the groom")]
DASHA_LORDS = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]


def _pl(name, kn):
    return N.PLANET_KN[N.PLANET_EN.index(name)] if kn else name


# meaning, then texts for full / partial / zero  (kn, en)
T = {
    "varna": (("ಆಧ್ಯಾತ್ಮಿಕ ಹೊಂದಾಣಿಕೆ ಮತ್ತು ಅಹಂಕಾರದ ಮಟ್ಟ; ದಂಪತಿಯ ಮನೋಭಾವ ಮತ್ತು ಸಂಸ್ಕಾರದ ಸಾಮ್ಯ", "Spiritual compatibility and ego level; similarity of outlook and upbringing"),
              ("ವರನ ವರ್ಣ ವಧುವಿನ ವರ್ಣಕ್ಕೆ ಸಮ ಅಥವಾ ಮೇಲ್ಮಟ್ಟದ್ದು: ಶುಭ.", "Groom's varna equals or exceeds the bride's: favourable."), None,
              ("ವರನ ವರ್ಣ ವಧುವಿನ ವರ್ಣಕ್ಕಿಂತ ಕೆಳಗಿದೆ. ಇದು ಒಂದೇ ಗುಣದ ಕೂಟ; ಇತರ ಕೂಟಗಳು ಬಲವಾಗಿದ್ದರೆ ಇದಕ್ಕೆ ಹೆಚ್ಚಿನ ತೂಕವಿಲ್ಲ.", "Groom's varna is below the bride's. It is worth only 1 point; with strong other kootas it carries little weight.")),
    "vashya": (("ದಂಪತಿಗಳ ನಡುವಿನ ಪರಸ್ಪರ ಆಕರ್ಷಣೆ, ಒಲವು ಮತ್ತು ಹೊಂದಿಕೊಳ್ಳುವ ಸ್ವಭಾವ", "Mutual attraction, affection and willingness to adjust"),
               ("ಪರಸ್ಪರ ವಶ್ಯ: ಒಲವು ಮತ್ತು ಹೊಂದಾಣಿಕೆ ಉತ್ತಮ.", "Mutual vashya: affection and adjustment are strong."),
               ("ಸಾಧಾರಣ ಆಕರ್ಷಣೆ: ಹೊಂದಿಕೊಂಡು ನಡೆಯುವ ಮನೋಭಾವ ಬೇಕು.", "Moderate attraction: a willingness to adjust is needed."),
               ("ವಶ್ಯ ಹೊಂದಾಣಿಕೆ ಇಲ್ಲ: ಅಭಿಪ್ರಾಯ ಭೇದಕ್ಕೆ ಅವಕಾಶ.", "No vashya compatibility: room for differences of opinion.")),
    "tara": (("ಆರೋಗ್ಯ, ಆಯುಷ್ಯ ಮತ್ತು ಒಟ್ಟು ಕ್ಷೇಮ (ಇಬ್ಬರ ನಕ್ಷತ್ರಗಳ ಪರಸ್ಪರ ತಾರಾಬಲ)", "Health, longevity and overall well-being (mutual tara bala of the two stars)"),
             ("ಎರಡೂ ಕಡೆಯ ತಾರಾ ಶುಭ: ಆರೋಗ್ಯ ಮತ್ತು ಕ್ಷೇಮ ಉತ್ತಮ.", "Tara is favourable both ways: health and welfare are good."),
             ("ಒಂದು ಕಡೆಯ ತಾರಾ ಅಶುಭ (ವಿಪತ್, ಪ್ರತ್ಯರಿ ಅಥವಾ ವಧ): ಆರೋಗ್ಯದ ಬಗ್ಗೆ ಜಾಗ್ರತೆ ವಹಿಸಿ.", "Tara is unfavourable one way (Vipat, Pratyari or Vadha): take care of health."),
             ("ಎರಡೂ ಕಡೆ ತಾರಾ ಅಶುಭ: ಆರೋಗ್ಯ ವಿಷಯದಲ್ಲಿ ದೋಷ; ಶಾಂತಿ ಮಾಡಿಸುವುದು ಸೂಕ್ತ.", "Tara is unfavourable both ways: a health-related defect; a shanti is advisable.")),
    "yoni": (("ದಾಂಪತ್ಯ ಸುಖ ಮತ್ತು ಸ್ವಭಾವದ ಹೊಂದಾಣಿಕೆ", "Marital harmony and natural compatibility"),
             ("ಒಂದೇ ಅಥವಾ ಮಿತ್ರ ಯೋನಿ: ದಾಂಪತ್ಯ ಸುಖ ಉತ್ತಮ.", "Same or friendly yoni: marital harmony is strong."),
             ("ಮಧ್ಯಮ ಹೊಂದಾಣಿಕೆ: ಸಾಮಾನ್ಯ ದಾಂಪತ್ಯ ಸುಖ.", "Moderate compatibility: ordinary marital harmony."),
             ("ವೈರ ಅಥವಾ ಅತಿ ಕಡಿಮೆ ಹೊಂದಾಣಿಕೆ ಯೋನಿ: ಸ್ವಭಾವ ಭೇದ, ಶಾರೀರಿಕ ಹೊಂದಾಣಿಕೆ ಕಡಿಮೆ.", "Enemy or very low-compatibility yonis: temperamental differences, weaker physical compatibility.")),
    "graha_maitri": (("ಮಾನಸಿಕ ಹೊಂದಾಣಿಕೆ, ಸ್ನೇಹ ಮತ್ತು ಪರಸ್ಪರ ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವ ಸಾಮರ್ಥ್ಯ; ಕುಟುಂಬ ಸೌಖ್ಯ", "Mental compatibility, friendship and understanding; family happiness"),
                     ("ರಾಶ್ಯಾಧಿಪತಿಗಳು ಒಂದೇ ಅಥವಾ ಪರಸ್ಪರ ಮಿತ್ರರು: ಮಾನಸಿಕ ಹೊಂದಾಣಿಕೆ ಉತ್ತಮ.", "Rasi lords are the same or mutual friends: mental rapport is strong."),
                     ("ರಾಶ್ಯಾಧಿಪತಿಗಳ ಸಂಬಂಧ ಸಮ ಅಥವಾ ಮಿಶ್ರ: ಮಧ್ಯಮ ಮಾನಸಿಕ ಹೊಂದಾಣಿಕೆ.", "Rasi lords are neutral or mixed: moderate mental rapport."),
                     ("ರಾಶ್ಯಾಧಿಪತಿಗಳು ಶತ್ರುಗಳು: ಮನೋಭಾವ ಭೇದ ಸಾಧ್ಯ.", "Rasi lords are enemies: differences of outlook are likely.")),
    "gana": (("ಸ್ವಭಾವ ಮತ್ತು ಪ್ರವೃತ್ತಿಗಳ ಹೊಂದಾಣಿಕೆ (ದೇವ, ಮನುಷ್ಯ, ರಾಕ್ಷಸ ಗಣ)", "Temperament and disposition (Deva, Manushya, Rakshasa gana)"),
             ("ಗಣ ಹೊಂದಾಣಿಕೆ ಉತ್ತಮ: ಸ್ವಭಾವ ಹೊಂದುತ್ತದೆ.", "Gana match is good: temperaments suit."),
             ("ಗಣ ಹೊಂದಾಣಿಕೆ ಮಧ್ಯಮ: ಸ್ವಲ್ಪ ಸ್ವಭಾವ ಭೇದ.", "Gana match is moderate: some difference in temperament."),
             ("ಗಣ ದೋಷ: ಸ್ವಭಾವ ಭೇದ ಹೆಚ್ಚು.", "Gana dosha: marked difference in temperament.")),
    "bhakoot": (("ದಂಪತಿಗಳ ಭಾವನಾತ್ಮಕ ಬಂಧ, ಕುಟುಂಬದ ಅಭಿವೃದ್ಧಿ, ಆರ್ಥಿಕ ಸ್ಥಿತಿ ಮತ್ತು ಸಂತಾನ", "Emotional bond, family growth, finances and children"),
                ("ರಾಶಿ ಸಂಬಂಧ ಶುಭ: ಭಾವನಾತ್ಮಕ ಬಂಧ ಮತ್ತು ಕುಟುಂಬ ಅಭಿವೃದ್ಧಿಗೆ ಅನುಕೂಲ.", "Rasi relation is favourable: supports emotional bond and family growth."), None,
                ("ಭಕೂಟ ದೋಷ (0/7).", "Bhakoot dosha (0/7).")),
    "nadi": (("ಆರೋಗ್ಯ, ಸಂತಾನ ಮತ್ತು ವಂಶಪಾರಂಪರ್ಯ ಹೊಂದಾಣಿಕೆ; ಅಷ್ಟಕೂಟದ ಅತಿ ಹೆಚ್ಚು (8) ಗುಣದ ಕೂಟ", "Health, progeny and heredity; the highest-weighted (8) koota"),
             ("ಭಿನ್ನ ನಾಡಿ: ಆರೋಗ್ಯ ಮತ್ತು ಸಂತಾನ ದೃಷ್ಟಿಯಿಂದ ಶುಭ.", "Different nadi: favourable for health and children."), None,
             ("ಏಕನಾಡಿ ದೋಷ (0/8).", "Same nadi dosha (0/8).")),
}
MEAN_D = {
    "dina": ("ಆರೋಗ್ಯ ಮತ್ತು ದೀರ್ಘಾಯುಷ್ಯ", "Health and longevity"), "gana": ("ಸ್ವಭಾವ ಹೊಂದಾಣಿಕೆ", "Temperament"),
    "mahendra": ("ಸಂತಾನ ವೃದ್ಧಿ ಮತ್ತು ಕುಟುಂಬ ಅಭಿವೃದ್ಧಿ", "Growth of children and family"),
    "stree_deergha": ("ವಧುವಿನ ದೀರ್ಘ ಸೌಭಾಗ್ಯ ಮತ್ತು ಸಂಪತ್ತು", "Bride's long marital fortune and prosperity"),
    "yoni": ("ದಾಂಪತ್ಯ ಸುಖ", "Marital harmony"), "rasi": ("ವಂಶ ವೃದ್ಧಿ ಮತ್ತು ಕುಟುಂಬ ಸೌಖ್ಯ", "Lineage and family happiness"),
    "rasyadhipati": ("ಪರಸ್ಪರ ಸ್ನೇಹ ಮತ್ತು ಮಾನಸಿಕ ಹೊಂದಾಣಿಕೆ", "Mutual friendship and mental rapport"),
    "vashya": ("ಪರಸ್ಪರ ಒಲವು ಮತ್ತು ವಶ್ಯತೆ", "Mutual affection and influence"),
    "rajju": ("ಸೌಮಾಂಗಲ್ಯ (ವೈವಾಹಿಕ ಆಯುಷ್ಯ): ಅತ್ಯಂತ ಮುಖ್ಯ", "Marital longevity (saumangalya): most important"),
    "vedha": ("ಪರಸ್ಪರ ಪೀಡಾಕಾರಕ ನಕ್ಷತ್ರ ಜೋಡಿ: ವೇಧ ಇದ್ದರೆ ನಿಷಿದ್ಧ", "Mutually afflicting star pair: vedha is prohibited")}


def _band(key, score, mx):
    if key in ("bhakoot", "nadi", "varna"):
        return "full" if score == mx else "zero"
    if score >= mx * 0.8:
        return "full"
    if score > 0 and score < mx * 0.8 and score >= mx * 0.3:
        return "part"
    return "zero" if score < mx * 0.3 else "part"


def build(bride_moon: float, groom_moon: float, lang="en", manglik=None, book=None):
    kn = lang == "kn"
    L = 0 if kn else 1  # index into (kn, en) tuples
    b, g = M._info(bride_moon), M._info(groom_moon)
    a = M.ashtakoota(bride_moon, groom_moon)
    d = M.dashakoota(bride_moon, groom_moon)
    tv = gunagrid.lookup(bride_moon, groom_moon, lang)   # the Ratnakara / Ontikoppal table verdict for this pair
    tbl = lambda kn_l, en_l, i: (kn_l if kn else en_l)[i]  # noqa: E731

    def person(i, moon):
        n, r = i["nak"], i["rasi"]
        yo, ga = M.NAK_YONI[n], M.NAK_GANA[n]
        nd = [0, 1, 2, 2, 1, 0][n % 6]
        va, vg = M.VARNA[r], M.vashya_group(moon)
        return {"rasi": N.pick(N.RASI_EN, N.RASI_KN, r, lang), "rasi_lord": _pl(M.LORD[r], kn),
                "nak": f"{N.pick(N.NAK_EN, N.NAK_KN, n, lang)} – {i['pada']}", "nak_lord": _pl(DASHA_LORDS[n % 9], kn),
                "gana": tbl(K["gana"], E["gana"], ga), "yoni": tbl(K["yoni"], E["yoni"], yo), "nadi": tbl(K["nadi"], E["nadi"], nd),
                "varna": (K["varna"] if kn else E["varna"])[va], "vashya": tbl(K["vashya"], E["vashya"], vg),
                "rajju": tbl(K["rajju"], E["rajju"], M.NAK_RAJJU[n])}

    pb, pg = person(b, bride_moon), person(g, groom_moon)
    labels = [("rasi", "ಜನ್ಮ ರಾಶಿ", "Janma rasi"), ("rasi_lord", "ರಾಶ್ಯಾಧಿಪತಿ", "Rasi lord"), ("nak", "ನಕ್ಷತ್ರ – ಪಾದ", "Nakshatra – pada"),
              ("nak_lord", "ನಕ್ಷತ್ರಾಧಿಪತಿ (ದಶಾನಾಥ)", "Nakshatra lord"), ("gana", "ಗಣ", "Gana"), ("yoni", "ಯೋನಿ", "Yoni"),
              ("nadi", "ನಾಡಿ", "Nadi"), ("varna", "ವರ್ಣ", "Varna"), ("vashya", "ವಶ್ಯ", "Vashya"), ("rajju", "ರಜ್ಜು", "Rajju")]
    profile = [{"label": l[1 if kn else 2], "bride": pb[l[0]], "groom": pg[l[0]]} for l in labels]

    # ---- ashtakoota detail
    ent = {e["key"]: e for e in a["kootas"]}
    vals = {}
    vb, vg = M.VARNA[b["rasi"]], M.VARNA[g["rasi"]]
    vals["varna"] = (pb["varna"], pg["varna"], "")
    vals["vashya"] = (pb["vashya"], pg["vashya"], "")
    c1, c2 = M._tara_count(b["nak"], g["nak"]), M._tara_count(g["nak"], b["nak"])
    t1, t2 = tbl(K["tara"], E["tara"], c1 % 9), tbl(K["tara"], E["tara"], c2 % 9)
    vals["tara"] = (f"{t1} ({c1})", f"{t2} ({c2})",
                    ("ವಧುವಿನಿಂದ ವರನಿಗೆ ಮತ್ತು ವರನಿಂದ ವಧುವಿಗೆ ತಾರಾ (ಎಣಿಕೆ ಆವರಣದಲ್ಲಿ). ಅಶುಭ ತಾರಾಗಳು: ವಿಪತ್, ಪ್ರತ್ಯರಿ, ವಧ." if kn else
                     "Bride→groom tara and groom→bride tara (counts in brackets). Vipat, Pratyari and Vadha are the unfavourable taras."))
    vals["yoni"] = (pb["yoni"], pg["yoni"], "")
    vals["graha_maitri"] = (pb["rasi_lord"], pg["rasi_lord"], "")
    vals["gana"] = (pb["gana"], pg["gana"], "")
    dd = (g["rasi"] - b["rasi"]) % 12 + 1
    bk_name = {2: "ದ್ವಿರ್ದ್ವಾದಶ", 12: "ದ್ವಿರ್ದ್ವಾದಶ", 5: "ನವಪಂಚಮ", 9: "ನವಪಂಚಮ", 6: "ಷಡಷ್ಟಕ", 8: "ಷಡಷ್ಟಕ"} if kn else \
              {2: "Dwirdwadasha", 12: "Dwirdwadasha", 5: "Navapancham", 9: "Navapancham", 6: "Shadashtaka", 8: "Shadashtaka"}
    vals["bhakoot"] = (pb["rasi"], pg["rasi"], (f"ವರನ ರಾಶಿ ವಧುವಿನ ರಾಶಿಯಿಂದ {dd}ನೇ" if kn else f"Groom's rasi is {dd} from the bride's") +
                       (f" ({bk_name[dd]})" if dd in bk_name else ""))
    vals["nadi"] = (pb["nadi"], pg["nadi"], "")

    ash = []
    for key in ["varna", "vashya", "tara", "yoni", "graha_maitri", "gana", "bhakoot", "nadi"]:
        e = ent[key]
        band = _band(key, e["score"], e["max"])
        tx = T[key]
        res = tx[{"full": 1, "part": 2, "zero": 3}[band]] or tx[3]
        ash.append({"key": key, "name": e["name_kn"] if kn else e["name_en"], "meaning": tx[0][L], "bride": vals[key][0],
                    "groom": vals[key][1], "extra": vals[key][2], "score": e["score"], "max": e["max"], "band": band,
                    "result": res[L]})

    # ---- doshas with cancellation
    nb, ng = [0, 1, 2, 2, 1, 0][b["nak"] % 6], [0, 1, 2, 2, 1, 0][g["nak"] % 6]
    lb, lg = M.LORD[b["rasi"]], M.LORD[g["rasi"]]
    dos = []
    # Vivaha Ghatitartha Chandrika p.87: stars for which nadi dosha is not counted, listed under each nadi
    NADI_FREE = {0: {11, 23, 24, 6, 5, 18, 0}, 1: {19, 16, 22, 7, 13, 10, 4}, 2: {2, 15, 8, 21, 9, 20, 3}}

    def dosha(name_kn, name_en, present, cancelled, text_kn, text_en):
        dos.append({"name": name_kn if kn else name_en, "status": "none" if not present else ("cancelled" if cancelled else "present"),
                    "text": text_kn if kn else text_en})
    if nb == ng:
        if b["rasi"] == g["rasi"] and b["nak"] != g["nak"]:
            dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", True, True, "ಒಂದೇ ರಾಶಿ, ಬೇರೆ ನಕ್ಷತ್ರ: ದೋಷ ಪರಿಹಾರ.", "Same rasi, different nakshatra: cancelled.")
        elif b["nak"] == g["nak"] and b["pada"] != g["pada"]:
            dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", True, True, "ಒಂದೇ ನಕ್ಷತ್ರ, ಬೇರೆ ಪಾದ: ದೋಷ ಪರಿಹಾರ.", "Same nakshatra, different pada: cancelled.")
        elif b["nak"] != g["nak"] and lb == lg and b["rasi"] != g["rasi"]:
            dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", True, True, "ಬೇರೆ ರಾಶಿ, ಒಂದೇ ರಾಶ್ಯಾಧಿಪತಿ: ದೋಷ ಪರಿಹಾರ.", "Different rasi with the same lord: cancelled.")
        elif b["nak"] in NADI_FREE[nb] and g["nak"] in NADI_FREE[nb]:
            dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", True, True, "ಘಟಿತಾರ್ಥ ಚಂದ್ರಿಕೆಯ ಪ್ರಕಾರ ಈ ನಾಡಿಯಲ್ಲಿ ಇಬ್ಬರ ನಕ್ಷತ್ರಗಳಿಗೂ ನಾಡಿ ದೋಷ ಇಲ್ಲ: ದೋಷ ಪರಿಹಾರ.", "Both stars are in the book's list (p.87) for which nadi dosha does not apply: cancelled.")
        else:
            dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", True, False, "ಇಬ್ಬರದೂ ಒಂದೇ ನಾಡಿ. ಪರಿಹಾರ ಸೂತ್ರ ಅನ್ವಯಿಸುವುದಿಲ್ಲ; ನಾಡಿ ಶಾಂತಿ ಬಗ್ಗೆ ಪುರೋಹಿತರನ್ನು ಕೇಳಿ.", "Same nadi and no cancellation applies; consult a purohit about nadi shanti.")
    else:
        dosha("ನಾಡಿ ದೋಷ", "Nadi dosha", False, False, "ಭಿನ್ನ ನಾಡಿ: ದೋಷವಿಲ್ಲ.", "Different nadi: no dosha.")
    bk_bad = dd in (2, 12, 5, 9, 6, 8)
    if bk_bad:
        ok = lb == lg or (M.rel(lb, lg) == 1 and M.rel(lg, lb) == 1)
        dosha("ಭಕೂಟ ದೋಷ", "Bhakoot dosha", True, ok, "ರಾಶ್ಯಾಧಿಪತಿಗಳು ಒಂದೇ ಅಥವಾ ಪರಸ್ಪರ ಮಿತ್ರರು: ದೋಷ ಪರಿಹಾರ." if ok else "ರಾಶ್ಯಾಧಿಪತಿಗಳ ಮೈತ್ರಿ ಇಲ್ಲ; ಪರಿಹಾರ ಇಲ್ಲ.",
               "Rasi lords are the same or mutual friends: cancelled." if ok else "Rasi lords are not friends; no cancellation.")
    else:
        dosha("ಭಕೂಟ ದೋಷ", "Bhakoot dosha", False, False, "ರಾಶಿ ಸಂಬಂಧ ಶುಭ: ದೋಷವಿಲ್ಲ.", "Favourable rasi relation: no dosha.")
    gb, gg = M.NAK_GANA[b["nak"]], M.NAK_GANA[g["nak"]]
    if gb == 2 and gg != 2:
        dosha("ಗಣ ದೋಷ", "Gana dosha", True, False, "ವಧು ರಾಕ್ಷಸ ಗಣ, ವರ ರಾಕ್ಷಸ ಅಲ್ಲ: ಶಾಸ್ತ್ರದಲ್ಲಿ ನಿಷಿದ್ಧ.", "Bride Rakshasa with a non-Rakshasa groom: prohibited in the texts.")
    elif {gb, gg} == {0, 2} or (gb != 2 and gg == 2):
        dosha("ಗಣ ದೋಷ", "Gana dosha", True, False, "ಗಣ ಹೊಂದಾಣಿಕೆ ದುರ್ಬಲ.", "Weak gana match.")
    else:
        dosha("ಗಣ ದೋಷ", "Gana dosha", False, False, "ಗಣ ದೋಷವಿಲ್ಲ.", "No gana dosha.")
    pm = {r["key"]: r for r in d["poruthams"]}
    rb, rg = M.NAK_RAJJU[b["nak"]], M.NAK_RAJJU[g["nak"]]
    if rb == rg and tv["ok"]:
        dosha("ರಜ್ಜು ದೋಷ", "Rajju dosha", True, True,
              "ಏಕ ರಜ್ಜು; ಆದರೆ ರತ್ನಾಕರ/ಒಂಟಿಕೊಪ್ಪಲ್ ಕೋಷ್ಟಕ ಈ ಜೋಡಿಗೆ ವಿವಾಹ ಶುಭ ಎಂದು ಹೇಳಿದೆ.",
              "Same rajju, but the Ratnakara / Ontikoppal table marks this pair shubha.")
    elif rb == rg:
        dosha("ರಜ್ಜು ದೋಷ", "Rajju dosha", True, False, RAJJU_EFFECT[rb][L] + ". ಇದು ಗಂಭೀರ ದೋಷ." if kn else RAJJU_EFFECT[rb][L] + ". This is a serious dosha.",
              RAJJU_EFFECT[rb][1] + ". This is a serious dosha.")
    else:
        dosha("ರಜ್ಜು ದೋಷ", "Rajju dosha", False, False, "ಭಿನ್ನ ರಜ್ಜು: ದೋಷವಿಲ್ಲ.", "Different rajju: no dosha.")
    if not pm["vedha"]["ok"] and tv["ok"]:
        dosha("ವೇಧ ದೋಷ", "Vedha dosha", True, True, "ವೇಧೆ ಜೋಡಿ; ಆದರೆ ರತ್ನಾಕರ/ಒಂಟಿಕೊಪ್ಪಲ್ ಕೋಷ್ಟಕ ಈ ಜೋಡಿಗೆ ವಿವಾಹ ಶುಭ ಎಂದು ಹೇಳಿದೆ.",
              "Vedha pair, but the Ratnakara / Ontikoppal table marks this pair shubha.")
    elif not pm["vedha"]["ok"]:
        dosha("ವೇಧ ದೋಷ", "Vedha dosha", True, False, "ನಕ್ಷತ್ರಗಳು ವೇಧೆ ಜೋಡಿ: ನಿಷಿದ್ಧ.", "The stars form a vedha pair: prohibited.")
    else:
        dosha("ವೇಧ ದೋಷ", "Vedha dosha", False, False, "ವೇಧೆ ಇಲ್ಲ.", "No vedha.")

    dmap = {x["name"]: x for x in dos}
    for card in ash:
        k = {"nadi": ("ನಾಡಿ ದೋಷ", "Nadi dosha"), "bhakoot": ("ಭಕೂಟ ದೋಷ", "Bhakoot dosha")}.get(card["key"])
        if k and dmap[k[0] if kn else k[1]]["status"] == "cancelled":
            card["result"] += (" ಪರಿಹಾರ: " if kn else " Cancellation: ") + dmap[k[0] if kn else k[1]]["text"]
            card["band"] = "cancelled"

    # ---- dashakoota detail
    c = M._tara_count(b["nak"], g["nak"])
    dash = []
    sd = "ನಿಂದಿತ (9ರೊಳಗೆ)" if c < 9 else ("ಮಧ್ಯಮ (9–18)" if c <= 18 else "ಉತ್ತಮ (18ಕ್ಕಿಂತ ಮೇಲೆ)")
    sd_en = "poor (below 9)" if c < 9 else ("medium (9–18)" if c <= 18 else "good (above 18)")
    for p in d["poruthams"]:
        k = p["key"]
        ok = p["ok"]
        if k == "stree_deergha":
            ok = c >= 9
            txt = (f"ವಧುವಿನ ನಕ್ಷತ್ರದಿಂದ ವರನ ನಕ್ಷತ್ರದವರೆಗೆ ಎಣಿಕೆ {c}: {sd}." if kn else f"Count from bride's star to groom's is {c}: {sd_en}.")
        elif k == "dina":
            txt = (f"ಎಣಿಕೆ {c}, ಶೇಷ {c % 9}: " + ("ಶುಭ (2, 4, 6, 8, 9)" if ok else "ಅಶುಭ")) if kn else f"Count {c}, remainder {c % 9}: " + ("favourable (2, 4, 6, 8, 9)" if ok else "unfavourable")
        elif k == "mahendra":
            txt = (f"ಎಣಿಕೆ {c}: " + ("ಶುಭ (4, 7, 10, 13, 16, 19, 22, 25)" if ok else "ಈ ಎಣಿಕೆ ಮಹೇಂದ್ರ ಅಲ್ಲ")) if kn else f"Count {c}: " + ("favourable (4, 7, 10, 13, 16, 19, 22, 25)" if ok else "not a Mahendra count")
        elif k == "gana":
            txt = f"{pb['gana']} / {pg['gana']}: " + (("ಹೊಂದುತ್ತದೆ" if ok else "ಹೊಂದುವುದಿಲ್ಲ") if kn else ("compatible" if ok else "not compatible"))
        elif k == "yoni":
            txt = f"{pb['yoni']} / {pg['yoni']}: " + (("ವೈರವಿಲ್ಲ" if ok else "ವೈರ ಯೋನಿ") if kn else ("no enmity" if ok else "enemy yonis"))
        elif k == "rasi":
            txt = (f"ವರನ ರಾಶಿ ವಧುವಿನ ರಾಶಿಯಿಂದ {dd}ನೇ: " + ("ಶುಭ (6ಕ್ಕಿಂತ ಮೇಲೆ)" if ok else "ಅಶುಭ (2 ರಿಂದ 6)")) if kn else \
                f"Groom's rasi is {dd} from the bride's: " + ("favourable (beyond 6th)" if ok else "unfavourable (2nd to 6th)")
        elif k == "rasyadhipati":
            txt = f"{pb['rasi_lord']} / {pg['rasi_lord']}: " + (("ಮೈತ್ರಿ" if ok else "ಶತ್ರುತ್ವ") if kn else ("friendly" if ok else "inimical"))
        elif k == "vashya":
            txt = f"{pb['vashya']} / {pg['vashya']}: " + (("ಹೊಂದುತ್ತದೆ" if ok else "ಹೊಂದುವುದಿಲ್ಲ") if kn else ("compatible" if ok else "not compatible"))
        elif k == "rajju":
            txt = f"{pb['rajju']} / {pg['rajju']}: " + (("ಭಿನ್ನ ರಜ್ಜು, ಶುಭ" if ok else "ಏಕ ರಜ್ಜು, ನಿಷಿದ್ಧ") if kn else ("different rajju, favourable" if ok else "same rajju, prohibited"))
        else:
            txt = ("ವೇಧ ಇಲ್ಲ, ಶುಭ" if ok else "ವೇಧ ಜೋಡಿ, ನಿಷಿದ್ಧ") if kn else ("no vedha, favourable" if ok else "vedha pair, prohibited")
        dash.append({"key": k, "name": p["name_kn"] if kn else p["name_en"], "meaning": MEAN_D[k][L], "ok": ok, "critical": p["weight"] == "critical", "text": txt})
    good = sum(1 for x in dash if x["ok"])
    crit = [x["name"] for x in dash if x["critical"] and not x["ok"]]
    # ---- Dwadasha koota (12 kootas of the Ratnakara / Ontikoppal table) -- the headline count
    DW = {  # key: (kn meaning, en meaning)
        "dina": ("ದಂಪತಿಗಳ ಆರೋಗ್ಯ ಮತ್ತು ಕ್ಷೇಮ (ನಕ್ಷತ್ರ ಎಣಿಕೆ)", "Health and well-being of the couple (star count)"),
        "gana": ("ಸ್ವಭಾವ ಹೊಂದಾಣಿಕೆ (ದೇವ, ಮನುಷ್ಯ, ರಾಕ್ಷಸ)", "Temperament (Deva, Manushya, Rakshasa)"),
        "mahendra": ("ಸಂತಾನ ಮತ್ತು ವಂಶ ವೃದ್ಧಿ", "Progeny and growth of the family"),
        "stri": ("ವಧುವಿನ ಸುಖ ಮತ್ತು ಸಮೃದ್ಧಿ (ಸ್ತ್ರೀದೀರ್ಘ)", "Lasting well-being and prosperity of the bride (Stri-deergha)"),
        "yoni": ("ದಾಂಪತ್ಯದ ಸ್ವಾಭಾವಿಕ ಹೊಂದಾಣಿಕೆ", "Natural compatibility in married life"),
        "rashi": ("ರಾಶಿ ಸಂಬಂಧ; ಕುಟುಂಬ ವೃದ್ಧಿ", "Relation of the signs; growth of the family"),
        "graha": ("ರಾಶ್ಯಾಧಿಪತಿಗಳ ಮೈತ್ರಿ; ಮನಸ್ಸಿನ ಹೊಂದಾಣಿಕೆ", "Friendship of the sign lords; harmony of mind"),
        "vashya": ("ಪರಸ್ಪರ ಆಕರ್ಷಣೆ ಮತ್ತು ಪ್ರಭಾವ", "Mutual attraction and influence"),
        "rajju": ("ದಾಂಪತ್ಯದ ಸ್ಥಿರತೆ (ಅತ್ಯಂತ ಮುಖ್ಯ)", "Stability of the marriage (most important)"),
        "vedha": ("ನಕ್ಷತ್ರ ವೇಧೆ ಇಲ್ಲದಿರುವುದು (ಅತ್ಯಂತ ಮುಖ್ಯ)", "Absence of star-vedha (most important)"),
        "varna": ("ಆತ್ಮಿಕ ಮತ್ತು ಸಾಮಾಜಿಕ ಹೊಂದಾಣಿಕೆ", "Spiritual and social fit"),
        "nadi": ("ಆರೋಗ್ಯ ಮತ್ತು ಸಂತಾನದ ಹೊಂದಾಣಿಕೆ", "Constitution and health of children"),
    }
    dwadasha = []
    for k in (book["kootas"] if book else []):
        ok = (k["points"] or 0) > 0 if k["points"] is not None else bool(k["mark"])
        txt = ((f"ಗುಣ {k['points']} / {k['max']}" if kn else f"{k['points']} of {k['max']} points") if k["points"] is not None
               else (("ಕೂಟ ಹೊಂದಿದೆ" if ok else "ಕೂಟ ಹೊಂದಿಲ್ಲ") if kn else ("koota satisfied" if ok else "koota not satisfied")))
        dwadasha.append({"key": k["key"], "name": k["name"], "meaning": DW[k["key"]][0 if kn else 1], "ok": ok,
                         "critical": k["key"] in ("rajju", "vedha"), "text": txt})
    matched12 = book["satisfied"] if book else sum(1 for x in dwadasha if x["ok"])
    if tv["ok"]:
        crit = []          # the book's own table is the authority: this pair is marked shubha

    # ---- overall summary
    total = book["total"] if book else a["total"]
    unresolved = [x["name"] for x in dos if x["status"] == "present" and x["name"] in (("ನಾಡಿ ದೋಷ", "ಭಕೂಟ ದೋಷ", "ರಜ್ಜು ದೋಷ", "ವೇಧ ದೋಷ") if kn else ("Nadi dosha", "Bhakoot dosha", "Rajju dosha", "Vedha dosha"))]
    if book:
        _pk = [x for x in book["kootas"] if x["points"] is not None]
        strong = [x["name"] for x in _pk if x["points"] == x["max"]]
        weak = [x["name"] for x in _pk if x["points"] == 0]
    else:
        strong = [x["name"] for x in ash if x["band"] == "full"]
        weak = [x["name"] for x in ash if x["band"] == "zero"]
    lines = []
    if book:
        lines.append((f"ಗುಣ (ಘಟಿತಾರ್ಥ ರತ್ನಾಕರ): {total:g} / 36 ({book['band']}). ಕನಿಷ್ಠ 18 ಗುಣ ಬೇಕು." if kn else
                      f"Guna (Ghatitartha Ratnakara): {total:g} / 36 ({book['band']}). A minimum of 18 is needed."))
    else:
      lines.append((f"ಅಷ್ಟಕೂಟ: {total:g} / 36 ({'ಅತ್ಯುತ್ತಮ' if total >= 33 else 'ಉತ್ತಮ' if total >= 25 else 'ಮಧ್ಯಮ (ಒಪ್ಪಬಹುದು)' if total >= 18 else 'ಕಡಿಮೆ'}). ಕನಿಷ್ಠ 18 ಗುಣ ಬೇಕು." if kn else
                    f"Ashtakoota: {total:g} / 36 ({a['verdict']}). A minimum of 18 is needed."))
    lines.append((f"ದ್ವಾದಶಕೂಟ: 12 ರಲ್ಲಿ {matched12} ಕೂಟ ಹೊಂದಿವೆ." if kn else f"Dwadasha koota: {matched12} of 12 kootas satisfied."))
    if strong:
        lines.append(("ಪೂರ್ಣ ಗುಣ ಪಡೆದ ಕೂಟಗಳು: " if kn else "Kootas with full points: ") + ", ".join(strong))
    if weak:
        lines.append(("ಗುಣ ಸಿಗದ ಕೂಟಗಳು: " if kn else "Kootas with zero points: ") + ", ".join(weak))
    lines.append(("ಪರಿಹಾರವಾಗದ ಮಹಾದೋಷಗಳು: " + (", ".join(unresolved) if unresolved else "ಇಲ್ಲ") if kn else
                  "Uncancelled major doshas: " + (", ".join(unresolved) if unresolved else "none")))
    if crit:
        lines.append(("ರಜ್ಜು/ವೇಧ ವಿಫಲ: ಶಾಸ್ತ್ರದಲ್ಲಿ ಇವು ಅತ್ಯಂತ ಮುಖ್ಯ." if kn else "Rajju/Vedha failed: these matter most in the texts."))
    if manglik is not None:
        lines.append(manglik)
    if tv["flag"] == "b":
        grade, gtxt = "bad", ("ರತ್ನಾಕರ/ಒಂಟಿಕೊಪ್ಪಲ್ ಕೋಷ್ಟಕದಲ್ಲಿ ಈ ಜೋಡಿ ಅಶುಭ (ಚೌಕದ ಗುರುತು); ಪುರೋಹಿತರ ಸಲಹೆ ಅಗತ್ಯ." if kn else
                              "Marked inauspicious in the Ratnakara / Ontikoppal table (boxed); consult a purohit.")
    elif crit or (unresolved and total < 18):
        grade, gtxt = "bad", ("ಈ ಜೋಡಿಗೆ ಶಿಫಾರಸು ಇಲ್ಲ; ಪುರೋಹಿತರ ಸಲಹೆ ಅಗತ್ಯ." if kn else "Not recommended as it stands; consult a purohit.")
    elif total >= 25 and not unresolved:
        grade, gtxt = "good", ("ಹೊಂದಾಣಿಕೆ ಶುಭ." if kn else "A favourable match.")
    elif total >= 18:
        grade, gtxt = "mid", ("ಮಧ್ಯಮ ಹೊಂದಾಣಿಕೆ: ಮೇಲಿನ ಸೂಚನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ." if kn else "A moderate match: review the points above.")
    else:
        grade, gtxt = "bad", ("ಗುಣ ಕಡಿಮೆ; ಶಿಫಾರಸು ಇಲ್ಲ." if kn else "Too few points; not recommended.")
    return {"profile": profile, "ashtakoota": ash, "total": total, "verdict": a["verdict"], "doshas": dos, "dashakoota": dash, "dwadasha": dwadasha,
            "matched": good, "matched12": matched12, "crit": bool(crit), "unresolved": unresolved, "summary": {"lines": lines, "grade": grade, "text": gtxt},
            "bride_head": f"{pb['nak']} · {pb['rasi']}", "groom_head": f"{pg['nak']} · {pg['rasi']}"}
