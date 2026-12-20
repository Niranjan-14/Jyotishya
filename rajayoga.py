"""Named yogas from Jataka Parijata (Vaidyanatha Dikshita; V. Subrahmanya Sastri's English translation), Adhyaya VII:
Lakshmi (slokas 152-153), Khadga (150-151) and Kalanidhi (158-159). The book's royal wording is turned into a
tendency towards standing and authority. Other yogas of that chapter (Sarada, Matsya, Kurma, Kusuma, Parijata and the
Nabhasa group) have conditions that are unclear in the translation and are not encoded yet.
Pages are from the Ranjan Publications edition (Vol. 2)."""
import grahabhava as G
from dashaphala import LORD, EXALT, KN as PKN
from bala import MOOLA

T = dict(G.T)
SRC = ("ಜಾತಕ ಪಾರಿಜಾತ", "Jataka Parijata")
KEND = (1, 4, 7, 10)


def compute(lons, lagna, rows, lang="en"):
    i = 0 if lang == "kn" else 1
    sg = {p: int(l // 30) % 12 for p, l in lons.items()}
    hs = {p: (s - lagna) % 12 + 1 for p, s in sg.items()}
    lord = lambda h: LORD[(lagna + h - 1) % 12]
    ratio = {r["planet"]: r["ratio"] for r in rows}
    out = []

    def add(key, title, tags, sl, pg):
        out.append({"kind": "raja", "key": key, "title": title[i], "text": " · ".join(T[t][i] for t in tags.split()),
                    "source": f"{SRC[i]} {'ಅಧ್ಯಾಯ' if i == 0 else 'Adh.'} VII, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}, {'ಪು.' if i == 0 else 'p.'} {pg}"})

    l9, l1, l2 = lord(9), lord(1), lord(2)
    # Lakshmi: 9th lord in a kendra that is its own moolatrikona sign; lagna lord exalted and strong
    if hs[l9] in KEND and sg[l9] == MOOLA[l9][0] and sg[l1] == EXALT[l1] and ratio.get(l1, 0) >= 1:
        add("lakshmi", ("ಲಕ್ಷ್ಮೀ ಯೋಗ", "Lakshmi yoga"), "authority_role pandita handsome child_sukha kirti dhani", "152-153", 464)
    # Khadga: 9th lord in the 2nd and 2nd lord in the 9th; lagna lord in a kendra or trikona
    if hs[l9] == 2 and hs[l2] == 9 and hs[l1] in (1, 4, 5, 7, 9, 10):
        add("khadga", ("ಖಡ್ಗ ಯೋಗ", "Khadga yoga"), "pandita dharmika mani kushala sushila", "150-151", 463)
    # Kalanidhi: Jupiter in the 2nd or 5th, joined or aspected by Mercury and Venus, or in a sign owned by one of them
    if hs["Jupiter"] in (2, 5):
        def joined_or_aspected(q):
            return sg[q] == sg["Jupiter"] or (sg["Jupiter"] - sg[q]) % 12 + 1 == 7
        ok = (joined_or_aspected("Mercury") and joined_or_aspected("Venus")) or LORD[sg["Jupiter"]] in ("Mercury", "Venus")
        if ok:
            add("kalanidhi", ("ಕಲಾನಿಧಿ ಯೋಗ", "Kalanidhi yoga"), "sahasi guni rajapriya authority_role fearless", "158-159", 466)
    return out
