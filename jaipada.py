"""Jaimini Sutras (Sastri), Adhyaya 1 Pada 1 Su.29-31 and Pada 3 Su.2-23: the Arudha (Pada) Lagna and what lies from it.
Arudha: count from the Lagna lord's sign as many signs as the lord is from the Lagna. Aspect (rashi drishti): a movable sign
aspects every fixed sign but the adjacent one, a fixed sign every movable sign but the adjacent one, a dual sign the other duals.
Only money and conduct tendencies are used; the verses on stomach disease and ageing are left out."""
from dashaphala import KN as PKN, LORD
import names as N

SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = {"Moon", "Mercury", "Jupiter", "Venus"}


def _kind(s):
    return s % 3   # 0 movable, 1 fixed, 2 dual


def aspects(a, b):
    """Does sign a aspect sign b by Jaimini's rule."""
    if a == b:
        return False
    ka, kb = _kind(a), _kind(b)
    if ka == 0 and kb == 1:
        return (b - a) % 12 != 1
    if ka == 1 and kb == 0:
        return (a - b) % 12 != 1
    return ka == 2 and kb == 2


def arudha(lagna, lord_sign):
    h = (lord_sign - lagna) % 12          # 0 = lagna lord in Lagna
    return (lord_sign + h) % 12


def all_padas(lons, lagna):
    """Pada of every house (K. N. Rao ch. 7): the lord's distance from its own house, counted again from the lord."""
    sg = {p: int(lons[p] // 30) % 12 for p in lons}
    out = {}
    for h in range(1, 13):
        sign = (lagna + h - 1) % 12
        lord = LORD[sign]
        out[h] = arudha(sign, sg[lord])
    return out


def compute(lons, lagna, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    nm = lambda p: PKN[p] if kn else p
    rs = lambda s: (N.RASI_KN if kn else N.RASI_EN)[s]
    sg = {p: int(lons[p] // 30) % 12 for p in lons}
    al = arudha(lagna, sg[LORD[lagna]])
    hs = (al - lagna) % 12 + 1
    pd = all_padas(lons, lagna)
    out = {"upapada": rs(pd[12]), "upapada_house": (pd[12] - lagna) % 12 + 1, "darapada": rs(pd[7]),
           "darapada_house": (pd[7] - lagna) % 12 + 1, "sign": rs(al), "house": hs, "image": None, "gain": [], "spend": [], "family": [], "notes": []}
    if hs in (1, 3, 4, 5, 7, 9, 10, 11):
        out["image"] = ("ಸಮಾಜದಲ್ಲಿ ನಿಮ್ಮ ಚಿತ್ರಣ ಸಹಾಯಕವಾಗಿದೆ; ಆತ್ಮವಿಶ್ವಾಸದಿಂದ ಮುಂದುವರಿಯಿರಿ.",
                        "Your public image works in your favour; carry it with confidence.")[i]
    elif hs in (6, 8, 12):
        out["image"] = ("ಸಮಾಜದಲ್ಲಿ ಇತರರು ನಿಮ್ಮನ್ನು ತಪ್ಪಾಗಿ ಅರ್ಥ ಮಾಡಿಕೊಳ್ಳಬಹುದು; ಮಾತು ಮತ್ತು ಒಪ್ಪಂದಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ, ಲಿಖಿತವಾಗಿ ಇಟ್ಟುಕೊಳ್ಳಿ.",
                        "Others may misread you in public; keep words and agreements clear and in writing.")[i]

    def seen(sign):
        """planets in or aspecting a sign"""
        return [p for p in SEVEN if sg[p] == sign or aspects(sg[p], sign)]

    # Su.2-5: 11th from Pada
    g11 = seen((al + 10) % 12)
    if g11:
        ben = [p for p in g11 if p in BEN]
        mal = [p for p in g11 if p not in BEN]
        out["gain"].append(("ಅರೂಢದಿಂದ 11ನೇ ಸ್ಥಾನದಲ್ಲಿ ಗ್ರಹ ಸಂಬಂಧವಿದೆ; ಸಂಪತ್ತು ಸಂಗ್ರಹಣೆಯ ಯೋಗ.",
                            "The 11th from the Arudha is occupied or aspected: a promise of accumulating wealth.")[i])
        if ben and not mal:
            out["gain"].append(("ಶುಭ ಗ್ರಹಗಳ ಸಂಬಂಧ: ಲಾಭ ನ್ಯಾಯಯುತ, ಕಾನೂನುಬದ್ಧ ಮಾರ್ಗಗಳಿಂದ.",
                                "Benefics involved: gains come by fair and lawful means.")[i])
        elif mal:
            out["gain"].append(("ಅಶುಭ ಗ್ರಹಗಳ ಸಂಬಂಧ: ಲಾಭದ ಮಾರ್ಗ ಶುದ್ಧವಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ; ಅಡ್ಡದಾರಿ, ಸಂಶಯಾಸ್ಪದ ವ್ಯವಹಾರ ಬೇಡ.",
                                "Malefics involved: check that each gain is clean; avoid shortcuts and doubtful deals.")[i])
    # Su.6-11: 12th from Lagna or Pada
    loss = {}
    for base in (lagna, al):
        for p in seen((base + 11) % 12):
            loss[p] = True
    if any(sg[p] == (b + 11) % 12 for p in SEVEN for b in (lagna, al)):
        out["spend"].append(("ಲಗ್ನ ಅಥವಾ ಅರೂಢದಿಂದ 12ನೇ ಸ್ಥಾನದಲ್ಲಿ ಗ್ರಹ ಇದೆ; ಖರ್ಚು ಆದಾಯಕ್ಕಿಂತ ಹೆಚ್ಚಾಗುವ ಪ್ರವೃತ್ತಿ. ತಿಂಗಳ ಬಜೆಟ್ ಮತ್ತು ಉಳಿತಾಯವನ್ನು ಮೊದಲೇ ಬೇರ್ಪಡಿಸಿ.",
                             "A planet sits in the 12th from the Lagna or Arudha: spending tends to outrun income. Set savings aside first and keep a monthly budget.")[i])
    adv = {
        "Mercury": (("ಬಂಧುಗಳ ಮೂಲಕ ಅಥವಾ ವ್ಯಾಜ್ಯಗಳಿಂದ ಹಣ ಖರ್ಚು; ಕೌಟುಂಬಿಕ ಹಣದ ವ್ಯವಹಾರಗಳನ್ನು ಲಿಖಿತದಲ್ಲಿ ಇಡಿ.",
                     "Money may leak through relatives or disputes; put family money matters in writing.")),
        "Jupiter": (("ತೆರಿಗೆ ಮತ್ತು ಸರ್ಕಾರಿ ಶುಲ್ಕಗಳ ಹೊರೆ; ಗಡುವಿಗೆ ಮೊದಲೇ ಪಾವತಿಸಿ, ದಾಖಲೆ ಸರಿಯಾಗಿಡಿ.",
                     "Weight of taxes and official dues; file early and keep records in order.")),
    }
    for p, t in adv.items():
        if p in loss:
            out["family"].append(t[i])
    if "Mars" in loss and "Saturn" in loss:
        out["family"].append(("ಸಹೋದರರ ಮೂಲಕ ಹಣದ ನಷ್ಟ ಸಾಧ್ಯ; ಸಾಲ ಕೊಡುವ ಮೊದಲು ಯೋಚಿಸಿ, ಜಾಮೀನು ಹಾಕಬೇಡಿ.",
                              "Money could be lost through brothers; think before lending and avoid standing guarantor.")[i])
    # Su.15-16: 2nd from Pada
    s2 = [p for p in SEVEN if sg[p] == (al + 1) % 12]
    if any(p in ("Moon", "Jupiter", "Venus") for p in s2):
        out["gain"].append(("ಅರೂಢದಿಂದ 2ನೇ ಸ್ಥಾನದಲ್ಲಿ ಚಂದ್ರ, ಗುರು ಅಥವಾ ಶುಕ್ರ: ಸಂಪತ್ತಿನ ಯೋಗ.",
                            "Moon, Jupiter or Venus in the 2nd from the Arudha: a promise of prosperity.")[i])
    # Su.119: malefics in 2nd and 8th from Lagna or Pada
    mal = {"Sun", "Mars", "Saturn"}
    for base, lab in ((lagna, ("ಲಗ್ನ", "Lagna")), (al, ("ಅರೂಢ", "Arudha"))):
        a = [p for p in SEVEN if sg[p] == (base + 1) % 12 and p in mal]
        b = [p for p in SEVEN if sg[p] == (base + 7) % 12 and p in mal]
        if a and b:
            out["notes"].append(("%s ದಿಂದ 2 ಮತ್ತು 8ನೇ ಸ್ಥಾನಗಳಲ್ಲಿ ಅಶುಭ ಗ್ರಹಗಳು: ಹಣಕಾಸಿನ ಒತ್ತಡದ ಪ್ರವೃತ್ತಿ; ತುರ್ತು ನಿಧಿ ಇಟ್ಟುಕೊಳ್ಳಿ." % lab[0],
                                 "Malefics in the 2nd and 8th from the %s: a tendency to money strain; keep an emergency fund." % lab[1])[i])
    return out
