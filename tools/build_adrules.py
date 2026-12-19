"""Build adrules.json from BPHS ch.52-60 text (paragraphs file made from the Santhanam/Sharma edition on archive.org).
Stores only structured data (condition tokens, outcome themes, verse numbers), not the book text."""
import re, json, sys
paras = json.load(open(sys.argv[1]))
CH = {"Sun": 52, "Moon": 53, "Mars": 54, "Rahu": 55, "Jupiter": 56, "Saturn": 57, "Mercury": 58, "Ketu": 59, "Venus": 60}
GOOD_T = [("marriage", r"marriage|wedding|nuptial"), ("children", r"birth of (a )?(son|children)|son\b|children|grandchildren|progeny"),
          ("house", r"\bhouse\b|mansion|residential|palace"), ("land", r"\bland\b|property|agricultur|field|cattle|buffalo"),
          ("vehicle", r"conveyance|palanquin|motor|horse|elephant|vehicle"), ("wealth", r"wealth|riches|money|grains|profit|ornament|clothes|garment|gem"),
          ("position", r"kingdom|king|government|position|commander|honour|recognition|authority|fame|renown|name and fame|status"),
          ("victory", r"destruction of (foes|enemies)|victory|vanquish"), ("comfort", r"comfort|happiness|pleasure|luxur|well-being|felicity|enjoyment|peace"),
          ("dharma", r"religious|deities|charit|pilgrim|pious|worship|devotion|sacrific"), ("health_ok", r"sound health|good health|recovery")]
BAD_T = [("family_strain", r"(distress|trouble|danger|death) to (the )?(wife|children|son|spouse)|wife and children|separation from wife|happiness to wife.*distress"),
         ("wealth_loss", r"loss of (wealth|money|grains|cattle|business|property|ventures|employment)|loss in (business|ventures)|destruction of (wealth|cattle|house|agricultur)|poverty"),
         ("kin_dispute", r"kinsmen|coparcener|brother|co-born|disputes?|quarrel|antagonis|inimical|enmity"),
         ("enemies_thieves", r"enem(y|ies)|thief|thieves|snake|wound|weapon"),
         ("health_care", r"fever|disease|pain|ailment|dysentery|rheumat|consumption|jaundice|urinary|burning|eye trouble|illness|ill health"),
         ("authority", r"wrath of the king|displeasure of the king|punishment|government (displeasure|wrath)|antagonism with the king|imprisonment"),
         ("travel", r"journey|exile|wander|foreign|far places|difficult places"),
         ("mind", r"mental|agony|anxiet|worr|fear|distress"),
         ("position_loss", r"loss of (position|status|reputation|honour)|degradation|humiliat|defam"),
         ("mother", r"mother")]
def themes(txt, table):
    return [k for k, rx in table if re.search(rx, txt, re.I)]
TOK = [("exalted", r"exaltation|exalted"), ("own", r"own (rasi|bhava|varg|navah)|multrikon"), ("kendra", r"kendr"), ("trikona", r"trikon"),
       ("labha", r"labh|11th|11\*|1 1th"), ("dusthana", r"\bari\b|randhr|vyaya|6th|8th|12th|81|12\*"), ("debil", r"debilitat|inauspicious bhava|inauspicious rasi"),
       ("enemy_rasi", r"enem(y|y's|ies)? rasi|inimical rasi"), ("combust", r"combust"), ("malefic", r"associated with (a )?malefic|yuti with (a )?malefic|malefics?\b"),
       ("benefic", r"(benefic)"), ("waning", r"waning"), ("weak", r"weak|without dignity|without strength"), ("friend_rasi", r"friendly rasi|friendly gr"),
       ("lagna_lord", r"lagn'?s lord|lord of lagn|lagn lord|ascendant"), ("md_lord_assoc", r"associated with the lord of the dasha|with the lord of the dasha"),
       ("yogakaraka", r"yog karak"), ("lord_9_10", r"lord of (dharm|karm)"), ("maraka", r"lord of (dhan|yuvati)|dhan'?s,? or yuvati|dhan, or yuvati|marak"),
       ("upachaya", r"upachaya"), ("strong", r"strength|powerful|endowed")]
def parse_sentence(verse, body):
    if re.search(r"remedial|japa|worship of|mantra|charit|in charity|giving in", body, re.I) and not re.search(r"\bif\b", body, re.I):
        return None
    mi = re.search(r"\b[Ii]f\b", body)
    if not mi:
        return None
    if body.lstrip().startswith(("If", "if")):
        cut = re.search(r"(there will|will be|will result|will be the|results? in|may be expected)", body)
        cond, res = (body[:cut.start()], body[cut.start():]) if cut else (body, body)
    else:
        cond, res = body[mi.start():], body[:mi.start()]
    rel_md = bool(re.search(r"from the lord of the dasha|to the lord of the dasha|from the lord of dasha|lord of the dasha", cond, re.I)) and not re.search(r"lagn", cond, re.I)
    toks = [k for k, rx in TOK if re.search(rx, cond, re.I)]
    g, b = themes(res, GOOD_T), themes(res, BAD_T)
    bad_words = len(re.findall(r"distress|loss|danger|trouble|disease|imprison|wrath|displeasure|antagon|quarrel|dispute|agony|pain|fear|fever|failure|destruction|premature|exile|unpalatable|slander|mental", res, re.I))
    good_words = len(re.findall(r"acqui|gain|prosper|happiness|success|favour|recognition|marriage|birth|fortune|comfort|felicity|enjoy|renown|fame|benevolen|opulence|luxur", res, re.I))
    pol = "bad" if bad_words > good_words else "good"
    mar = bool(re.search(r"premature death|death-like|fear of premature", res, re.I))
    th = (b if pol == "bad" else g) or []
    NEG = {"dusthana", "debil", "enemy_rasi", "combust", "malefic", "waning", "weak", "maraka"}
    POS = {"exalted", "own", "kendra", "trikona", "labha", "benefic", "friend_rasi", "strong", "yogakaraka", "lord_9_10", "upachaya"}
    if "benefic" in toks and re.search(r"without", cond, re.I):
        toks = [t for t in toks if t != "benefic"] + ["no_benefic"]
    toks = [t for t in toks if t != "strong"]
    if pol == "good":
        toks = [t for t in toks if t not in NEG or t == "maraka" and False]
    else:
        toks = [t for t in toks if t not in POS or t == "benefic" and False]
    if pol == "bad" and "maraka" in toks and len(toks) > 1:
        toks = [t for t in toks if t != "maraka"]
    return {"verse": verse, "rel_md": rel_md, "tokens": toks, "pol": pol, "themes": th, "maraka_note": mar}

def parse(p):
    m = re.match(r"\s*(\d+(?:\s?[-–]\s?\d+)?)[^\s]*\.\s*(.*)", p)
    if not m: return []
    verse, body = m.group(1).replace(" ", ""), m.group(2)
    sents = re.split(r"(?<=[a-z\)])\. (?=[A-Z])", body)
    outl = []
    for st in sents:
        r = parse_sentence(verse, st)
        if r: outl.append(r)
    return outl
out = {}
for md, items in paras.items():
    for ad, p in items:
        for r in parse(p):
            if not r["tokens"] or (not r["themes"] and not r["maraka_note"]):
                continue
            r["ch"] = CH[md]
            out.setdefault(md, {}).setdefault(ad, []).append(r)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False)
n = sum(len(v) for a in out.values() for v in a.values())
print("rules:", n, "pairs with rules:", sum(len(a) for a in out.values()))
if len(sys.argv) > 3:
    md = sys.argv[3]
    for ad, rs in out[md].items():
        for r in rs: print(md, ad, r["ch"], r["verse"], "relMD" if r["rel_md"] else "lagna", r["tokens"], r["pol"], r["themes"], "MARAKA" if r["maraka_note"] else "")
