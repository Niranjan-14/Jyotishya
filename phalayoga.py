"""Yogas from Phaladeepika (Mantreswara; V. Subrahmanya Sastri's English translation, 1950), Adhyaya VI.
Only yogas that follow from planet positions alone are encoded (Pancha-Mahapurusha, Sunapha group, Vesi group,
Kartari, Amala, Vasumat, Kesari/Sakata). Results are worded as tendencies; lines about death, length of life
and family loss are dropped. Raja yogas of Adhyaya VII need degree and amsa checks and are not encoded yet."""
from dashaphala import EXALT, KN as PKN
from bala import OWN
import grahabhava as G

T = G.T
BEN = ("Mercury", "Jupiter", "Venus")      # benefics other than the Moon
MAL = ("Mars", "Saturn")                   # malefics other than the Sun
KEND = (1, 4, 7, 10)
SRC = ("ಫಲದೀಪಿಕಾ", "Phaladeepika")
MP = {"Mars": ("ರುಚಕ", "Ruchaka", "sahasi enemies_win dhani authority_role mani"),
      "Mercury": ("ಭದ್ರ", "Bhadra", "buddhi sushila pandita vakta dhani"),
      "Jupiter": ("ಹಂಸ", "Hamsa", "sajjana handsome dharmika authority_role"),
      "Venus": ("ಮಾಲವ್ಯ", "Malavya", "dhani child_sukha bhagya sukhi vahana kirti pandita"),
      "Saturn": ("ಶಶ", "Sasa", "janapriya strong_body authority_role conduct_care")}
T = dict(T, sajjana=("ಸಜ್ಜನರ ಮೆಚ್ಚುಗೆ", "esteemed by the good"))


def _tx(tags, i):
    return " · ".join(T[t][i] for t in tags.split())


def compute(lons, lagna, lang="en"):
    i = 0 if lang == "kn" else 1
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    hl = {p: (s - lagna) % 12 + 1 for p, s in sg.items()}
    ms = sg["Moon"]
    hm = {p: (s - ms) % 12 + 1 for p, s in sg.items()}
    out = []

    def add(kind, key, title, tags, sl, extra=""):
        out.append({"kind": kind, "key": key, "title": f"{title[i]}", "text": _tx(tags, i) + extra,
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if i == 0 else 'Adh.'} VI, {'ಪು.' if i == 0 else 'p.'} {sl}"})

    # Pancha-Mahapurusha: planet in own or exalted sign in a kendra (from Lagna, or from the Moon)
    cnt = 0
    for p, (kn, en, tags) in MP.items():
        if sg[p] in OWN[p] or sg[p] == EXALT[p]:
            if hl[p] in KEND:
                cnt += 1
                add("raja", f"mp_{p}", (f"{kn} ಮಹಾಪುರುಷ ಯೋಗ", f"{en} Mahapurusha yoga"), tags, "47-48")
            elif hm[p] in KEND and p != "Moon":
                add("raja", f"mpm_{p}", (f"{kn} ಮಹಾಪುರುಷ ಯೋಗ (ಚಂದ್ರನಿಂದ)", f"{en} Mahapurusha yoga (from the Moon)"), tags, "48")
    if cnt >= 2:
        add("raja", "mp_count", ("ಬಹು ಮಹಾಪುರುಷ ಯೋಗ", "Several Mahapurusha yogas"), "authority_role kirti",
            "3", (" · ಒಟ್ಟು " + str(cnt) + " ಯೋಗ" if i == 0 else f" · {cnt} of the 5 yogas present, so the standing is stronger"))

    # Sunapha / Anapha / Durudhara / Kemadruma (planets other than the Sun, from the Moon)
    others = [p for p in ("Mars", "Mercury", "Jupiter", "Venus", "Saturn")]
    n2 = [p for p in others if hm[p] == 2]
    n12 = [p for p in others if hm[p] == 12]
    if n2 and n12:
        add("raja", "durudhara", ("ದುರುಧರ ಯೋಗ", "Durudhara yoga"), "dhani vahana dani bandhu", "48-49")
    elif n2:
        add("raja", "sunapha", ("ಸುನಫಾ ಯೋಗ", "Sunapha yoga"), "svarjita dhani pandita authority_role", "48-49")
    elif n12:
        add("raja", "anapha", ("ಅನಫಾ ಯೋಗ", "Anapha yoga"), "strong_body sushila kirti sukhi", "48-49")
    else:
        kendra_lagna = any(hl[p] in KEND for p in lons if p not in ("Moon", "Rahu", "Ketu") and p != "Sun") or \
            any(hl[p] in KEND for p in ("Sun",))
        kendra_moon = any(hm[p] in KEND for p in lons if p not in ("Moon", "Rahu", "Ketu"))
        if not (kendra_lagna or kendra_moon):
            add("care", "kemadruma", ("ಕೇಮದ್ರುಮ ಯೋಗ", "Kemadruma yoga"), "comfort_care money_care humiliation_care", "49",
                " · " + ("ಗ್ರಂಥದ ಪ್ರಕಾರ ಕೇಂದ್ರದಲ್ಲಿ ಗ್ರಹವಿದ್ದರೆ ಈ ಯೋಗ ಭಂಗವಾಗುತ್ತದೆ" if i == 0 else "the book cancels it when a planet stands in a kendra"))

    # Vesi / Vosi / Ubhayachari: planets other than the Moon, from the Sun
    ss = sg["Sun"]
    hs = {p: (s - ss) % 12 + 1 for p, s in sg.items()}
    for kind, hh, nm, key in (("2", 2, ("ವೇಶಿ", "Vesi"), "vesi"), ("12", 12, ("ವಾಸಿ", "Vasi"), "vasi")):
        b = [p for p in BEN if hs[p] == hh]
        m = [p for p in MAL if hs[p] == hh]
        if b and not m:
            add("raja", f"s{key}", (f"ಶುಭ {nm[0]} ಯೋಗ", f"Subha {nm[1]} yoga"),
                "handsome sukhi punya sahasi" if key == "vesi" else "kirti janapriya dani rajapriya", "50-51")
        elif m and not b:
            add("care", f"a{key}", (f"ಅಶುಭ {nm[0]} ಯೋಗ", f"Asubha {nm[1]} yoga"), "conduct_care hate_care humiliation_care", "50-51")
    if any(hs[p] == 2 for p in BEN) and any(hs[p] == 12 for p in BEN) and \
            not any(hs[p] in (2, 12) for p in MAL):
        add("raja", "subhobhaya", ("ಶುಭೋಭಯಚರಿ ಯೋಗ", "Subhobhayachari yoga"), "handsome sweet_speech vakta kirti dhani", "51")

    # Kartari: benefics (or malefics) in both the 2nd and the 12th from the Lagna
    b2 = any(hl[p] == 2 for p in BEN + ("Moon",)); b12 = any(hl[p] == 12 for p in BEN + ("Moon",))
    m2 = any(hl[p] == 2 for p in MAL + ("Sun", "Rahu", "Ketu")); m12 = any(hl[p] == 12 for p in MAL + ("Sun", "Rahu", "Ketu"))
    if b2 and b12 and not (m2 or m12):
        add("raja", "subhakartari", ("ಶುಭಕರ್ತರಿ ಯೋಗ", "Subha-kartari yoga"), "fearless prasanna dhani", "52")
    elif m2 and m12 and not (b2 or b12):
        add("care", "papakartari", ("ಪಾಪಕರ್ತರಿ ಯೋಗ", "Papa-kartari yoga"), "money_care comfort_care", "52")

    # Amala: a benefic in the 10th from the Lagna or from the Moon
    if any(hl[p] == 10 for p in BEN) or any(hm[p] == 10 for p in BEN):
        add("raja", "amala", ("ಅಮಲ ಯೋಗ", "Amala yoga"), "kirti dhani child_sukha buddhi authority_role", "53-54")
    # Vasumat: benefics in upachaya houses (3, 6, 10, 11) from the Lagna or the Moon, all of them
    for name, hh in (("from the Lagna", hl), ("from the Moon", hm)):
        if all(any(hh[p] in (3, 6, 10, 11) for p in [q]) for q in BEN):
            add("raja", f"vasumat_{name[-5:]}", (f"ವಸುಮತ್ ಯೋಗ ({'ಲಗ್ನದಿಂದ' if 'Lagna' in name else 'ಚಂದ್ರನಿಂದ'})", f"Vasumat yoga ({name})"),
                "dhani dhana_growth", "53-54")

    # Kesari (Moon in a kendra from Jupiter) and Sakata (Moon 6/8/12 from Jupiter, unless the Moon is in a kendra from the Lagna)
    mj = (sg["Moon"] - sg["Jupiter"]) % 12 + 1
    if mj in KEND:
        add("raja", "kesari", ("ಕೇಸರಿ (ಗಜಕೇಸರಿ) ಯೋಗ", "Kesari (Gajakesari) yoga"), "enemies_win vakta kirti buddhi svarjita", "52-53")
    elif mj in (6, 8, 12) and hl["Moon"] not in KEND:
        add("care", "sakata", ("ಶಕಟ ಯೋಗ", "Sakata yoga"), "fortune_care comfort_care", "52-53")
    return out
