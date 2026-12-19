"""Reference data (muhurta rules for 21 samskaras/works and gochara results) transcribed as facts
from the Ontikoppal Mysuru Panchanga 2025-26 general-information pages (printed pp. 101-102),
re-expressed in our own wording. Sets are 0-indexed: nakshatra 0=Ashwini..26=Revati,
lagna/rasi 0=Mesha..11=Meena, vara 0=Sunday..6=Saturday, tithi 1..15 (paksha-relative)."""
from datetime import datetime
import astro as A
import ssmodel as SS
import names as N

MON, WED, THU, FRI = 1, 3, 4, 5
_ALL_LUCKY = {2, 3, 5, 7, 10, 13}


def _w(key, en, kn, vara, tithi, nak, lagna, kala_en, kala_kn, note_en, note_kn, vara_mid=(), nak_mid=(), lagna_mid=(), masa=None):
    return dict(key=key, en=en, kn=kn, vara=sorted(vara), vara_mid=sorted(vara_mid), tithi=sorted(tithi),
                nak=sorted(nak), nak_mid=sorted(nak_mid), lagna=sorted(lagna), lagna_mid=sorted(lagna_mid),
                kala_en=kala_en, kala_kn=kala_kn, note_en=note_en, note_kn=note_kn, masa=masa)


WORKS = [
    _w("nisheka", "Nisheka", "ನಿಷೇಕ", {1, 3, 4, 5}, {2, 3, 5, 7, 10}, {0, 3, 11, 12, 14, 16, 18, 20, 21, 23, 25, 26},
       {1, 2, 3, 5, 6, 8, 10, 11}, "Night; after the first 4 nights of the cycle, avoiding the 11th and 13th, up to the 16th night",
       "ರಾತ್ರಿ; ಋತುವಾದ ಮೊದಲ 4 ರಾತ್ರಿ, 11 ಮತ್ತು 13ನೇ ರಾತ್ರಿ ಬಿಟ್ಟು 16ನೇ ರಾತ್ರಿವರೆಗೆ", "Lagna shuddhi.", "ಲಗ್ನಶುದ್ಧಿ."),
    _w("garbhadhana", "Garbhadhana", "ಗರ್ಭಾಧಾನ", {1, 3, 4, 5}, {2, 3, 5, 7, 10}, {3, 11, 12, 14, 16, 20, 21, 23, 25},
       {1, 2, 3, 4, 5, 6, 8, 11}, "Night; after the first 4 nights of the cycle, avoiding 11 and 13, up to the 16th",
       "ರಾತ್ರಿ; ಋತುವಾದ ಮೊದಲ 4, 11, 13ನೇ ರಾತ್ರಿ ಬಿಟ್ಟು 16ರವರೆಗೆ", "Lagna shuddhi.", "ಲಗ್ನಶುದ್ಧಿ."),
    _w("pumsavana", "Pumsavana", "ಪುಂಸವನ", {1, 3, 5}, {2, 3, 5, 7, 10}, {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 25, 26},
       {0, 8, 11}, "3rd month of the first pregnancy", "ಮೊದಲ ಗರ್ಭದ 3ನೇ ತಿಂಗಳು", "Navama (9th) shuddhi.", "ನವಮಶುದ್ಧಿ."),
    _w("simanta", "Simantonnayana", "ಸೀಮಂತ", {1, 3, 5}, {2, 3, 5, 7, 10}, {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 18, 20, 21, 22, 23, 25, 26},
       {0, 8, 11}, "4th, 6th or 8th month of the first pregnancy", "ಮೊದಲ ಗರ್ಭದ 4, 6, 8ನೇ ತಿಂಗಳು",
       "Navama shuddhi; neither Moon nor malefics in the 1st, 4th, 8th, 9th, 12th.", "ನವಮಶುದ್ಧಿ; 1, 4, 8, 9, 12ರಲ್ಲಿ ಚಂದ್ರ ಮತ್ತು ಪಾಪಗ್ರಹರು ಇರಬಾರದು."),
    _w("namakarana", "Namakarana (naming)", "ನಾಮಕರಣ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 3, 4, 6, 7, 9, 11, 12, 14, 16, 20, 21, 22, 23, 25, 26},
       {1, 4, 7, 10}, "11th, 12th, 16th, 20th or 22nd day after birth", "ಜನನವಾದ 11, 12, 16, 20, 22ನೇ ದಿನ", "Ashtama shuddhi.", "ಅಷ್ಟಮಶುದ್ಧಿ."),
    _w("vastra", "First new clothes", "ಶಿಶುವಿಗೆ ಹೊಸ ವಸ್ತ್ರಧಾರಣೆ", {3, 4, 5}, {3, 5, 10, 13}, {0, 7, 11, 12, 13, 14, 16, 20, 25, 26},
       {1, 2, 3, 5, 6, 8, 11}, "-", "-", "Benefics in the 1st, 4th, 5th, 7th, 9th, 10th; forenoon.", "1, 4, 5, 7, 9, 10ರಲ್ಲಿ ಶುಭಗ್ರಹರು; ಪೂರ್ವಾಹ್ನ."),
    _w("toggle", "Placing the baby in the cradle", "ತೊಟ್ಟಿಲು ತೂಗಿಸುವುದು", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 3, 4, 6, 12, 13, 14, 15, 16, 17, 18, 20, 25, 26},
       {1, 2, 3, 5, 8, 11}, "1st, 3rd or 5th month", "1, 3, 5ನೇ ತಿಂಗಳು", "Ashtama shuddhi.", "ಅಷ್ಟಮಶುದ್ಧಿ."),
    _w("annaprashana", "Annaprashana (first rice)", "ಅನ್ನಪ್ರಾಶನ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 21, 22, 23, 25, 26},
       {1, 2, 3, 8, 11}, "6th, 8th, 10th or 12th month for a boy; 5th, 7th, 9th or 11th for a girl; Shukla paksha, daytime",
       "ಗಂಡು ಮಗುವಿಗೆ 6, 8, 10, 12ನೇ ತಿಂಗಳು; ಹೆಣ್ಣಿಗೆ 5, 7, 9, 11ನೇ ತಿಂಗಳು; ಶುಕ್ಲಪಕ್ಷ, ಹಗಲು",
       "Dasama shuddhi; Mercury, Jupiter, Venus or full Moon in lagna is good; no Shukra asta.", "ದಶಮಶುದ್ಧಿ; ಲಗ್ನದಲ್ಲಿ ಬುಧ, ಗುರು, ಶುಕ್ರ, ಪೂರ್ಣಚಂದ್ರ ಶುಭ; ಶುಕ್ರಾಸ್ತ ಕೂಡದು."),
    _w("karnavedha", "Karnavedha (ear piercing)", "ಕರ್ಣವೇಧನ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {4, 5, 6, 7, 11, 12, 13, 20, 21, 22, 25, 26},
       {1, 2, 3, 5, 8, 11}, "12th or 16th day, or 6th, 7th, 8th month; daytime forenoon", "12, 16ನೇ ದಿನ, ಅಥವಾ 6, 7, 8ನೇ ತಿಂಗಳು; ಹಗಲು ಪೂರ್ವಾಹ್ನ",
       "Ashtama shuddhi.", "ಅಷ್ಟಮಶುದ್ಧಿ."),
    _w("chaula", "Chaulakarma (first haircut)", "ಚೌಲ (ಚೂಡಾಕರ್ಮ)", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 4, 6, 7, 12, 13, 21, 22},
       {1, 2, 3, 5, 8, 11}, "3rd or 5th year; Uttarayana, even months; forenoon", "3, 5ನೇ ವರ್ಷ; ಉತ್ತರಾಯಣ, ಸಮಮಾಸ; ಪೂರ್ವಾಹ್ನ",
       "Ashtama shuddhi; benefics in 1, 4, 5, 7, 9, 10, 11. Not while the mother is pregnant.", "ಅಷ್ಟಮಶುದ್ಧಿ; ತಾಯಿ ಗರ್ಭಿಣಿಯಾಗಿರುವಾಗ ಚೌಲ ಕೂಡದು.",
       nak_mid={3, 11, 14, 16, 20, 25}),
    _w("aksharabhyasa", "Aksharabhyasa", "ಅಕ್ಷರಾಭ್ಯಾಸ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 5, 6, 12, 13, 14, 16, 21, 26},
       {1, 2, 4, 5, 7, 8, 10, 11}, "5th year, 5th month; Uttarayana; forenoon", "5ನೇ ವರ್ಷ, 5ನೇ ಮಾಸ; ಉತ್ತರಾಯಣ; ಪೂರ್ವಾಹ್ನ",
       "Ashtama shuddhi; Purna-chandra period (Shukla 5 to Krishna 5).", "ಅಷ್ಟಮಶುದ್ಧಿ; ಪೂರ್ಣಚಂದ್ರಕಾಲ (ಶುಕ್ಲ 5 ರಿಂದ ಕೃಷ್ಣ 5)."),
    _w("vidyarambha", "Vidyarambha", "ವಿದ್ಯಾರಂಭ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 4, 6, 7, 10, 12, 13, 14, 18, 19, 24},
       {0, 3, 6, 9}, "Daytime", "ಹಗಲು", "Anadhyayana tithis are inauspicious.", "ಅನಧ್ಯಯನ ತಿಥಿಗಳು ಅಶುಭ."),
    _w("upanayana", "Upanayana", "ಉಪನಯನ", {3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 21, 22, 23, 25},
       {0, 1, 2, 3, 4, 10, 11}, "7th to 11th year; Uttarayana; Shukla 5 to Krishna 5; forenoon", "7 ರಿಂದ 11ನೇ ವರ್ಷ; ಉತ್ತರಾಯಣ; ಶುಕ್ಲ 5 ರಿಂದ ಕೃಷ್ಣ 5 ರವರೆಗೆ; ಪೂರ್ವಾಹ್ನ",
       "Ashtama shuddhi; no malefics in 1, 4, 8, 10 and no Moon in lagna; not on anadhyayana days; not while the mother is pregnant.",
       "ಅಷ್ಟಮಶುದ್ಧಿ; 1, 4, 8, 10ರಲ್ಲಿ ಪಾಪಗ್ರಹ ಮತ್ತು ಲಗ್ನದಲ್ಲಿ ಚಂದ್ರ ಕೂಡದು; ಅನಧ್ಯಯನ ದಿನ ಕೂಡದು.", vara_mid={1},
       masa={0, 1, 2, 9, 10, 11}),
    _w("vivaha", "Vivaha (marriage)", "ವಿವಾಹ", {3, 4, 5}, {2, 3, 5, 7, 10}, {3, 4, 9, 11, 12, 14, 16, 18, 20, 26},
       {1, 2, 3, 5, 6, 8, 11}, "Uttarayana", "ಉತ್ತರಾಯಣ", "Saptama shuddhi.", "ಸಪ್ತಮಶುದ್ಧಿ.", vara_mid={1}, masa={1, 2, 7, 8, 10, 11}),
    _w("vadhupravesha", "Vadhu Pravesha", "ವಧೂ ಪ್ರವೇಶ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 3, 4, 6, 7, 11, 12, 13, 14, 16, 17, 20, 21, 23, 25},
       {1, 2, 3, 5, 6, 8, 11}, "6th, 8th, 10th, 12th, 14th or 16th day after the wedding (even without panchanga shuddhi)",
       "ವಿವಾಹ ದಿನದಿಂದ 6, 8, 10, 12, 14, 16ನೇ ದಿನ", "Dvadasha shuddhi; night is good.", "ದ್ವಾದಶಶುದ್ಧಿ; ರಾತ್ರಿ ಶುಭ."),
    _w("hosabatte", "Wearing new clothes", "ಹೊಸ ಬಟ್ಟೆ ಧರಿಸುವುದು", {3, 4, 5}, {2, 3, 5, 7, 10, 13}, {3, 6, 7, 11, 12, 13, 14, 16, 20, 23, 25, 26},
       {1, 2, 3, 5, 6, 8, 11}, "-", "-", "Tritiya shuddhi.", "ತೃತೀಯಶುದ್ಧಿ."),
    _w("prayana", "Journey (Prayana)", "ಪ್ರಯಾಣ ಯಾತ್ರೆ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {0, 4, 6, 7, 11, 12, 16, 18, 20, 21, 22, 26},
       {0, 1, 3, 6, 8, 9, 11}, "Shukla paksha", "ಶುಕ್ಲಪಕ್ಷ", "Ashtama shuddhi; avoid Vara-shoola, Yogini and Dik-shoola directions.", "ಅಷ್ಟಮಶುದ್ಧಿ; ವಾರಶೂಲೆ, ಯೋಗಿನಿ, ದಿಕ್ಶೂಲ ದಿಕ್ಕುಗಳಿಗೆ ಹೋಗಬಾರದು."),
    _w("koopa", "Koopa (digging a well)", "ಕೂಪಾರಂಭ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {3, 7, 9, 12, 16, 21, 25, 26},
       {3, 9, 11}, "-", "-", "Good with Moon in lagna and Venus in the 7th. A well in the east, west or north is auspicious.",
       "ಲಗ್ನದಲ್ಲಿ ಚಂದ್ರ ಶುಕ್ರರಿದ್ದರೆ ಶುಭ; ಪೂರ್ವ, ಪಶ್ಚಿಮ, ಉತ್ತರ ದಿಕ್ಕುಗಳಲ್ಲಿ ಬಾವಿ ತೆಗೆದರೆ ಶುಭ."),
    _w("griharambha", "Griharambha (foundation)", "ಗೃಹಾರಂಭ", {3, 4, 5}, {3, 5, 7, 10, 13}, {0, 3, 4, 7, 11, 12, 13, 20, 21, 25},
       {1, 4, 10}, "Months: Chaitra, Vaishakha, Shravana, Kartika, Magha (not in an adhika or kshaya masa)",
       "ಚೈತ್ರ, ವೈಶಾಖ, ಶ್ರಾವಣ, ಕಾರ್ತಿಕ, ಮಾಘ", "Chaturtha and Ashtama shuddhi. Lagna: Vrishabha, Simha, Kumbha best; Mesha, Karka, Tula medium.",
       "ಚತುರ್ಥ ಮತ್ತು ಅಷ್ಟಮಶುದ್ಧಿ. ಲಗ್ನ: ವೃಷಭ, ಸಿಂಹ, ಕುಂಭ ಉತ್ತಮ; ಮೇಷ, ಕರ್ಕ, ತುಲಾ ಮಧ್ಯಮ.", lagna_mid={0, 3, 6}, masa={0, 1, 4, 7, 10}),
    _w("griha_pravesha", "Griha Pravesha (house-warming)", "ಗೃಹಪ್ರವೇಶ", {1, 3, 4, 5}, {2, 3, 5, 7, 10, 13}, {3, 4, 11, 13, 16, 20, 22, 23, 25, 26},
       {1, 4, 10}, "Uttarayana: Magha, Phalguna, Vaishakha, Jyeshtha", "ಉತ್ತರಾಯಣ: ಮಾಘ, ಫಾಲ್ಗುಣ, ವೈಶಾಖ, ಜ್ಯೇಷ್ಠ",
       "Dvadasha shuddhi; day entry avoids Karka, Simha, Kanya, Tula, Vrischika, Dhanus, Kumbha masas. The entry lagna must not be the 8th from the owner's janma lagna or rasi.",
       "ದ್ವಾದಶಶುದ್ಧಿ; ಯಜಮಾನನ ಜನ್ಮಲಗ್ನ ಮತ್ತು ಜನ್ಮರಾಶಿಗೆ ಪ್ರವೇಶ ಲಗ್ನವು ಅಷ್ಟಮವಾಗಬಾರದು.", masa={10, 11, 1, 2}),
    _w("beejavapana", "Beejavapana (sowing)", "ಬೀಜಾವಾಪನ", {0, 1, 3, 4, 5}, {5, 7, 13, 15}, {0, 3, 4, 7, 9, 11, 12, 13, 14, 16, 18, 20, 21, 22, 25, 26},
       {1, 2, 3, 5, 7, 8, 11}, "-", "-", "Saptama shuddhi.", "ಸಪ್ತಮಶುದ್ಧಿ."),
]
BY_KEY = {w["key"]: w for w in WORKS}
AVOID_YOGAS_EN = "Guru/Shukra asta, Vishkambha, Parigha, Vyatipata, Vaidhriti, days of tithi-nakshatra overlap, and the 21 maha-doshas are to be avoided for all auspicious works."
AVOID_YOGAS_KN = "ಗುರು/ಶುಕ್ರ ಅಸ್ತ, ವಿಷ್ಕಂಭ, ಪರಿಘ, ವ್ಯತೀಪಾತ, ವೈಧೃತಿ, ತಿಥಿ-ನಕ್ಷತ್ರ ಉಪರಿ ದಿನಗಳು ಮತ್ತು ಏಕವಿಂಶತಿ ಮಹಾದೋಷಗಳ ದಿನಗಳು ಶುಭಕಾರ್ಯಗಳಿಗೆ ವರ್ಜ್ಯ."


def info(lang="en"):
    kn = lang == "kn"
    out = []
    for w in WORKS:
        out.append({
            "key": w["key"], "name": w["kn"] if kn else w["en"],
            "vara": [N.pick(N.VARA_EN, N.VARA_KN, i, lang) for i in w["vara"]],
            "vara_mid": [N.pick(N.VARA_EN, N.VARA_KN, i, lang) for i in w["vara_mid"]],
            "tithi": w["tithi"],
            "nak": [N.pick(N.NAK_EN, N.NAK_KN, i, lang) for i in w["nak"]],
            "nak_mid": [N.pick(N.NAK_EN, N.NAK_KN, i, lang) for i in w["nak_mid"]],
            "lagna": [N.pick(N.RASI_EN, N.RASI_KN, i, lang) for i in w["lagna"]],
            "lagna_mid": [N.pick(N.RASI_EN, N.RASI_KN, i, lang) for i in w["lagna_mid"]],
            "kala": w["kala_kn"] if kn else w["kala_en"], "note": w["note_kn"] if kn else w["note_en"],
        })
    return {"works": out, "avoid": AVOID_YOGAS_KN if kn else AVOID_YOGAS_EN}


# ---- Gochara (transit results counted from the natal Moon sign) ---------------------------------
# (english, kannada, nature +1 good / 0 mixed / -1 bad); houses 1..12. Groups follow the book's columns:
# Sun, Moon, Mars/Saturn/Rahu/Ketu (one shared column), Mercury, Jupiter, Venus.
def _g(rows):
    return {i + 1: r for i, r in enumerate(rows)}

_T = {
    "ill": ("Illness", "ವ್ಯಾಧಿ", -1), "anx": ("Anxiety", "ವ್ಯಾಕುಲ", -1), "aus": ("Auspicious", "ಶುಭ", 1),
    "enm": ("Fear of enemies", "ಶತ್ರುಭಯ", -1), "dis": ("Disease", "ರೋಗ", -1), "gain": ("Monetary gain", "ದ್ರವ್ಯಲಾಭ", 1),
    "bodyc": ("Bodily comfort", "ದೇಹಸೌಖ್ಯ", 1), "wloss": ("Loss of wealth", "ಧನಹಾನಿ", -1), "disf": ("Fear of disease", "ರೋಗಭಯ", -1),
    "obs": ("Obstacles and changes in work", "ಕಾರ್ಯವಿಕಲ್ಪ", -1), "joy": ("Contentment", "ಸಂತೋಷ", 1), "disp": ("Displacement", "ಸ್ಥಾನಚಲನೆ", -1),
    "comg": ("Growth of comfort", "ಸೌಖ್ಯವೃದ್ಧಿ", 1), "illg": ("Worsening of illness", "ರೋಗವೃದ್ಧಿ", -1), "lazy": ("Delay and inertia in work", "ಕಾರ್ಯತಾಮಸ", -1),
    "wish": ("Fulfilment of wishes", "ಇಷ್ಟಾರ್ಥಸಿದ್ಧಿ", 1), "exp": ("Expenses", "ಧನವ್ಯಯ", -1), "mind": ("Mental distress", "ಬುದ್ಧಿಕ್ಲೇಶ", -1),
    "opp": ("Opposition", "ವಿರೋಧ", -1), "hard": ("Hardship", "ಕಷ್ಟಪ್ರಾಪ್ತಿ", -1), "pros": ("Prosperity", "ಲಕ್ಷ್ಮೀಕರ", 1),
    "fear": ("Fear and quarrels", "ಭಯ, ಕಲಹ", -1), "death": ("Fear of grave danger", "ಮೃತ್ಯುಭಯ", -1), "fail": ("Fear of failure in work", "ಕಾರ್ಯನಷ್ಟ ಭಯ", -1),
    "mloss": ("Loss of money", "ದ್ರವ್ಯನಷ್ಟ", -1), "feast": ("Pleasant meals", "ಸುಖಭೋಜನ", 1), "ploss": ("Loss of position", "ಸ್ಥಾನನಾಶ", -1),
    "wl": ("Loss of wealth", "ಧನನಾಶ", -1), "news": ("Good news", "ಪ್ರಿಯವಾರ್ತೆ", 1), "grief": ("Grief", "ಶೋಕ", -1),
    "fav": ("Favourable", "ಅನುಕೂಲ", 1), "wife": ("Comfort from spouse", "ಸ್ತ್ರೀ ಸೌಖ್ಯ", 1), "trav": ("Travel", "ಪ್ರಯಾಣ", 0),
    "know": ("Growth of knowledge", "ಜ್ಞಾನವೃದ್ಧಿ", 1), "frl": ("Loss of friendship", "ಸ್ನೇಹನಾಶ", -1), "rel": ("Comfort from relatives", "ಬಂಧು ಸೌಖ್ಯ", 1),
    "dish": ("Disrepute", "ಅಪಕೀರ್ತಿ", -1), "pain": ("Mental pain", "ಮನೋವ್ಯಥೆ", -1), "wlth": ("Wealth", "ಸಂಪತ್ತು", 1),
    "hloss": ("Heavy loss", "ಆತಿನಷ್ಟ", -1), "bodyp": ("Bodily affliction", "ಶರೀರಪೀಡೆ", -1), "wgain": ("Gain of wealth", "ಧನಲಾಭ", 1),
    "grow": ("Growth of auspicious things", "ಶುಭವೃದ್ಧಿ", 1), "outg": ("Outgo of money", "ದ್ರವ್ಯವ್ಯಯ", -1), "sgain": ("Auspicious gain", "ಶುಭಲಾಭ", 1),
    "shat": ("Disease and fear of enemies", "ವ್ಯಾಧಿ, ಶತ್ರುಭಯ", -1), "loss": ("Loss", "ನಷ್ಟ", -1),
}
_COLS = {
    "Sun":      ["ill", "anx", "aus", "enm", "dis", "gain", "disp", "bodyp", "fear", "wgain", "grow", "exp"],
    "Moon":     ["bodyc", "wloss", "gain", "disf", "obs", "joy", "comg", "illg", "lazy", "bodyc", "wish", "exp"],
    "Mars":     ["mind", "shat", "gain", "opp", "hard", "pros", "fear", "death", "fail", "mloss", "gain", "enm"],
    "Mercury":  ["trav", "aus", "mind", "know", "dish", "gain", "grief", "fav", "loss", "pros", "joy", "hloss"],
    "Jupiter":  ["pain", "gain", "ill", "frl", "gain", "disf", "wife", "anx", "wlth", "ploss", "wgain", "outg"],
    "Venus":    ["comg", "pros", "comg", "rel", "gain", "ploss", "ill", "news", "gain", "wl", "feast", "sgain"],
}
_COLS["Moon"][9] = "wgain"   # 10th from Moon: comfort of position (book: sthana-saukhya)
_T["sthsau"] = ("Comfort of position", "ಸ್ಥಾನಸೌಖ್ಯ", 1)
_COLS["Moon"][9] = "sthsau"
_COLS["Sun"][9] = "wgain"
for _p in ("Saturn", "Rahu", "Ketu"):
    _COLS[_p] = _COLS["Mars"]
GOCHARA = {p: _g([_T[k] for k in c]) for p, c in _COLS.items()}
TRANSIT_PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]


def transits(moon_rasi: int, lagna: int, when: datetime, system="ontikoppal", lang="en"):
    """Current (at `when`) sidereal rasi of each graha, its house from the natal Moon, and the book's result."""
    import chart as C
    jd = A.to_jd(when)
    kn = lang == "kn"
    lons = {}
    for name, body in C.BODIES:
        l, spd = A.lon_speed(body, jd)
        if name == "Moon" and system == "ontikoppal":
            l = SS.moon_lon(jd)
        lons[name] = (l, spd < 0 and name not in ("Sun", "Moon"))
    r = A.rahu_lon(jd)
    lons["Rahu"], lons["Ketu"] = (r, True), ((r + 180) % 360, True)
    rows, score = [], 0
    for p in TRANSIT_PLANETS:
        l, retro = lons[p]
        rs = A.rasi_of(l)
        h = (rs - moon_rasi) % 12 + 1
        en, knx, nat = GOCHARA[p][h]
        score += nat
        rows.append({"planet": C._label(p, lang), "key": p, "rasi": N.pick(N.RASI_EN, N.RASI_KN, rs, lang),
                     "deg": round(l % 30, 2), "retro": retro, "from_moon": h, "from_lagna": (rs - lagna) % 12 + 1,
                     "result": knx if kn else en, "nature": nat})
    return {"as_of": when.replace(tzinfo=None).isoformat(timespec="minutes"), "rows": rows, "score": score}


def gochara_table(lang="en"):
    kn = lang == "kn"
    return {p: {h: {"t": v[1] if kn else v[0], "n": v[2]} for h, v in GOCHARA[p].items()}
            for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus")}


# ---- Anandadi yogas (book p.79): 28 yogas counted from a weekday-specific start nakshatra; Abhijit is the 22nd ----
ANANDADI = [  # (en, kn, result_en, result_kn, kind)
    ("Ananda", "ಆನಂದ", "Success in work", "ಕಾರ್ಯಸಿದ್ಧಿ", "good"), ("Kaladanda", "ಕಾಲದಂಡ", "Death", "ಮೃತ್ಯು", "bad"),
    ("Dhumra", "ಧೂಮ್ರ", "Inauspicious", "ಅಶುಭ", "bad"), ("Prajapati", "ಪ್ರಜಾಪತಿ", "Good fortune", "ಸೌಭಾಗ್ಯ", "good"),
    ("Saumya", "ಸೌಮ್ಯ", "Comfort", "ಸೌಖ್ಯ", "good"), ("Dhvanksha", "ಧ್ವಾಂಕ್ಷ", "Expense", "ಧನವ್ಯಯ", "bad"),
    ("Dhvaja", "ಧ್ವಜ", "Auspicious", "ಶುಭ", "good"), ("Srivatsa", "ಶ್ರೀವತ್ಸ", "Prosperity", "ಸಂಪತ್ತಿ", "good"),
    ("Vajra", "ವಜ್ರ", "Decay", "ಕ್ಷಯ", "bad"), ("Mudgara", "ಮುದ್ಗರ", "Loss of wealth", "ಸಂಪತ್ತಿನಾಶ", "bad"),
    ("Chhatra", "ಛತ್ರ", "Royal honour", "ರಾಜಸನ್ಮಾನ", "good"), ("Mitra", "ಮಿತ್ರ", "Bodily health", "ದೇಹಪುಷ್ಟಿ", "good"),
    ("Manasa", "ಮಾನಸ", "Mental satisfaction", "ಮಾನಸಸಂತುಷ್ಟಿ", "good"), ("Padma", "ಪದ್ಮ", "Gain of wealth", "ಧನಪ್ರಾಪ್ತಿ", "good"),
    ("Lumba", "ಲಂಬಕ", "Loss of wealth", "ಧನಹಾನಿ", "bad"), ("Utpata", "ಉತ್ಪಾತ", "Loss of life", "ಪ್ರಾಣನಾಶ", "bad"),
    ("Mrityu", "ಮೃತ್ಯು", "Death", "ಮರಣ", "bad"), ("Kana", "ಕಾಣ", "Distress", "ಕ್ಲೇಶ", "bad"),
    ("Siddhi", "ಸಿದ್ಧಿ", "Success in work", "ಕಾರ್ಯಸಿದ್ಧಿ", "good"), ("Shubha", "ಶುಭ", "Welfare", "ಕಲ್ಯಾಣ", "good"),
    ("Amrita", "ಅಮೃತ", "Gain", "ಲಾಭ", "good"), ("Musala", "ಮುಸಲ", "Loss of wealth", "ಧನಕ್ಷಯ", "bad"),
    ("Gada", "ಗದಾ", "Fear", "ಭಯ", "bad"), ("Matanga", "ಮಾತಂಗ", "Growth of family", "ಕುಲವೃದ್ಧಿ", "good"),
    ("Rakshasa", "ರಾಕ್ಷಸ", "Great calamity", "ಮಹಾರಿಷ್ಟ", "bad"), ("Chara", "ಚರ", "Failure of work", "ಕಾರ್ಯನಾಶ", "bad"),
    ("Sthira", "ಸ್ಥಿರ", "Gain in work", "ಕಾರ್ಯಲಾಭ", "good"), ("Vardhamana", "ವರ್ಧಮಾನ", "Prosperity", "ಸಮೃದ್ಧಿ", "good"),
]
ANANDADI_START = [0, 4, 8, 12, 16, 20, 23]   # nakshatra (0-based) of the 1st yoga for Sun..Sat (Ashwini, Mrigashira, Ashlesha, Hasta, Anuradha, Uttarashadha, Shatabhisha)


def anandadi(wd: int, nak: int, lang="en"):
    pos = lambda n: n if n <= 20 else n + 1     # Abhijit occupies slot 21 of the 28
    i = (pos(nak) - pos(ANANDADI_START[wd])) % 28
    e, k, re, rk, kind = ANANDADI[i]
    kn = lang == "kn"
    return {"no": i + 1, "name": k if kn else e, "result": rk if kn else re, "kind": kind}


# ---- Panchaka (book p.77-78) ----
DHRUVA = {0: 5, 1: 7, 9: 2, 10: 4, 11: 6}
PANCHAKA = {1: ("Mrityu", "ಮೃತ್ಯು"), 2: ("Agni", "ಅಗ್ನಿ"), 4: ("Raja", "ರಾಜ"), 6: ("Chora", "ಚೋರ"), 8: ("Roga", "ರೋಗ")}


def panchaka(tithi_no: int, wd: int, nak: int, lang="en"):
    """tithi_no 1..30 (or 1..15 for paksha-counted works), wd 0=Sun, nak 0-based. Returns per-lagna remainder."""
    kn = lang == "kn"
    out = []
    for lg in range(12):
        r = (tithi_no + wd + 1 + nak + 1 + lg + 1 + DHRUVA.get(lg, 0)) % 9
        nm = PANCHAKA.get(r)
        out.append({"rasi": N.pick(N.RASI_EN, N.RASI_KN, lg, lang), "rem": r, "ok": nm is None,
                    "name": (nm[1] if kn else nm[0]) if nm else ("ನಿಷ್ಪಂಚಕ" if kn else "Nishpanchaka"),
                    "when": ("ರಾತ್ರಿ ವರ್ಜ್ಯ" if kn else "avoid at night") if r in (6, 8) else
                            ("ಹಗಲು ವರ್ಜ್ಯ" if kn else "avoid by day") if r in (2, 4) else
                            ("ಸದಾ ವರ್ಜ್ಯ" if kn else "always avoid") if r == 1 else ""})
    return out


# ---- Tara bala / Chandra bala (book p.77) ----
TARA = [("Paramamitra", "ಪರಮಮೈತ್ರ", True), ("Janma", "ಜನ್ಮ", False), ("Sampat", "ಸಂಪತ್", True), ("Vipat", "ವಿಪತ್", False),
        ("Kshema", "ಕ್ಷೇಮ", True), ("Pratyak", "ಪ್ರತ್ಯಕ್", False), ("Sadhaka", "ಸಾಧಕ", True), ("Vadha", "ವಧ", False),
        ("Mitra", "ಮೈತ್ರ", True)]
CHANDRA = [None, ("Bodily comfort", "ದೇಹಸೌಖ್ಯ", True), ("Quarrel", "ಕಲಹ", False), ("Gain of wealth", "ದ್ರವ್ಯಲಾಭ", True),
           ("Fear of disease", "ರೋಗಭಯ", False), ("Changes in work", "ಕಾರ್ಯವಿಕಲ್ಪ", False), ("Destruction of enemies", "ಶತ್ರುನಾಶ", True),
           ("Growth of comfort", "ಸೌಖ್ಯವೃದ್ಧಿ", True), ("Increase of illness", "ರೋಗವೃದ್ಧಿ", False), ("Delay in work", "ಕಾರ್ಯತಾಮಸ", False),
           ("Growth in career", "ಉದ್ಯೋಗವೃದ್ಧಿ", True), ("Fulfilment of wishes", "ಇಷ್ಟಾರ್ಥಸಿದ್ಧಿ", True), ("Expense", "ಧನವ್ಯಯ", False)]


def tara_bala(janma_nak: int, day_nak: int, lang="en"):
    n = (day_nak - janma_nak) % 27 + 1
    e, k, ok = TARA[n % 9]
    return {"count": n, "name": k if lang == "kn" else e, "ok": ok}


def chandra_bala(janma_rasi: int, day_rasi: int, lang="en"):
    h = (day_rasi - janma_rasi) % 12 + 1
    e, k, ok = CHANDRA[h]
    return {"house": h, "name": k if lang == "kn" else e, "ok": ok}


# ---- Directions (book p.77, p.79) ----
_DIRS = ["East", "Agneya (SE)", "South", "Nairutya (SW)", "West", "Vayavya (NW)", "North", "Ishanya (NE)", "Sky", "Earth"]
_DIRS_KN = ["ಪೂರ್ವ", "ಆಗ್ನೇಯ", "ದಕ್ಷಿಣ", "ನೈಋತ್ಯ", "ಪಶ್ಚಿಮ", "ವಾಯವ್ಯ", "ಉತ್ತರ", "ಈಶಾನ್ಯ", "ಆಕಾಶ", "ಭೂಮಿ"]
_YOG_KR = [[6], [8], [10], [9], [1, 11], [2, 12], [7], [3, 13], [4, 14], [5, 15]]     # Krishna tithis per direction
_YOG_SH = [[1, 11], [3, 13], [5, 15], [4, 14], [6], [7], [2, 12], [8], [9], [10]]    # Shukla tithis per direction


def yogini_direction(paksha_tithi: int, shukla: bool, lang="en"):
    tbl = _YOG_SH if shukla else _YOG_KR
    for i, ts in enumerate(tbl):
        if paksha_tithi in ts:
            return (_DIRS_KN if lang == "kn" else _DIRS)[i]


VAKRA_DAY = ["South-West", "Ishanya-Agneya", "West-North", "Agneya-Nairutya", "North-East", "Nairutya-Vayavya",
             "East-South", "Vayavya-Ishanya", "South-West", "Ishanya-Agneya", "North-West", "Agneya-Nairutya"]
VAKRA_NIGHT = ["North-East", "Nairutya-Vayavya", "East-South", "Vayavya-Ishanya", "South-West", "Ishanya-Agneya",
               "North-West", "Agneya-Nairutya", "North-East", "Nairutya-Vayavya", "East-South", "Vayavya-Ishanya"]


# ---- Per-rasi auspicious attributes (book pp.70-71, generic part) ----
_G = {"ruby": ("Ruby", "ಮಾಣಿಕ್ಯ"), "pearl": ("Pearl", "ಮುತ್ತು"), "coral": ("Coral", "ಹವಳ"), "emerald": ("Emerald", "ಪಚ್ಚೆ"),
      "topaz": ("Yellow sapphire (topaz)", "ಪುಷ್ಯರಾಗ"), "diamond": ("Diamond", "ವಜ್ರ"), "blue": ("Blue sapphire", "ನೀಲ")}
_C = {"red": ("Red", "ಕೆಂಪು"), "yellow": ("Yellow", "ಹಳದಿ"), "saffron": ("Saffron", "ಕೇಸರಿ"), "white": ("White", "ಬಿಳಿ"),
      "green": ("Green", "ಹಸಿರು"), "black": ("Black", "ಕಪ್ಪು"), "grass": ("Grass green", "ಹುಲ್ಲುಹಸಿರು"),
      "dark": ("Dark green-black", "ಶ್ಯಾಮ"), "blue": ("Blue", "ನೀಲಿ"), "copper": ("Copper", "ತಾಮ್ರ")}
_D = {"S": ("South", "ದಕ್ಷಿಣ"), "SE": ("South-East", "ಆಗ್ನೇಯ"), "N": ("North", "ಉತ್ತರ"), "NW": ("North-West", "ವಾಯವ್ಯ"),
      "E": ("East", "ಪೂರ್ವ"), "W": ("West", "ಪಶ್ಚಿಮ"), "NE": ("North-East", "ಈಶಾನ್ಯ")}
# vara 0=Sun..6=Sat
RASI_LUCKY = [
    dict(vara=[0, 2, 4], gems=["coral", "ruby", "topaz"], colours=["red", "yellow", "saffron"], dir="S", nums=[1, 2, 3, 9], dates=[1, 10, 17]),
    dict(vara=[3, 5, 6], gems=["diamond", "emerald", "blue"], colours=["white", "green", "black"], dir="SE", nums=[5, 6, 8], dates=[6, 9, 15, 18, 24, 27]),
    dict(vara=[3, 5, 0], gems=["ruby", "emerald", "diamond"], colours=["red", "grass", "dark"], dir="N", nums=[3, 5, 6, 8], dates=[5, 14, 23]),
    dict(vara=[1, 2, 4], gems=["pearl", "coral", "topaz"], colours=["white", "red", "yellow"], dir="NW", nums=[2, 3, 9], dates=[2, 7, 11, 16, 20, 25, 29]),
    dict(vara=[0, 1, 2, 4], gems=["ruby", "pearl", "coral", "topaz"], colours=["red", "yellow", "white", "green"], dir="E", nums=[1, 3, 5, 9], dates=[1, 4, 10, 13, 19, 22, 28, 31]),
    dict(vara=[3, 5, 0], gems=["ruby", "emerald", "diamond"], colours=["red", "grass", "dark"], dir="N", nums=[3, 5, 6, 8], dates=[5, 14, 23]),
    dict(vara=[3, 5, 6], gems=["diamond", "emerald", "blue"], colours=["white", "green", "black"], dir="SE", nums=[5, 6, 8], dates=[6, 9, 15, 18, 24, 27]),
    dict(vara=[0, 2, 4], gems=["coral", "ruby", "topaz"], colours=["red", "yellow", "saffron"], dir="S", nums=[1, 2, 3, 9], dates=[1, 10, 27]),
    dict(vara=[0, 2, 4, 6], gems=["coral", "ruby", "topaz", "blue"], colours=["yellow", "red", "saffron", "copper"], dir="NE", nums=[1, 3, 8, 9], dates=[3, 9, 12, 18, 21, 27, 30]),
    dict(vara=[3, 5, 6], gems=["diamond", "emerald", "blue"], colours=["blue", "green", "yellow"], dir="W", nums=[4, 5, 6, 8], dates=[1, 10, 19, 28]),
    dict(vara=[3, 5, 6], gems=["diamond", "emerald", "blue"], colours=["blue", "green", "yellow"], dir="W", nums=[4, 5, 6, 8], dates=[1, 10, 19, 28]),
    dict(vara=[0, 2, 4, 6], gems=["ruby", "topaz", "blue", "coral"], colours=["yellow", "red", "saffron", "copper"], dir="NE", nums=[1, 3, 8, 9], dates=[3, 9, 12, 18, 21, 27, 30]),
]


def rasi_lucky(i: int, lang="en"):
    k = 1 if lang == "kn" else 0
    r = RASI_LUCKY[i]
    return {"rasi": N.pick(N.RASI_EN, N.RASI_KN, i, lang),
            "vara": [N.pick(N.VARA_EN, N.VARA_KN, v, lang) for v in r["vara"]],
            "gems": [_G[g][k] for g in r["gems"]], "colours": [_C[c][k] for c in r["colours"]],
            "direction": _D[r["dir"]][k], "numbers": r["nums"], "dates": r["dates"]}


# ---- Vakra Rahu chakra (book p.79): facing direction of Rahu per clock hour ----
_VK_KN = {"South-West": "ನೈಋತ್ಯ", "Ishanya-Agneya": "ಈಶಾನ್ಯ–ಆಗ್ನೇಯ", "West-North": "ಪಶ್ಚಿಮ–ಉತ್ತರ", "Agneya-Nairutya": "ಆಗ್ನೇಯ–ನೈಋತ್ಯ",
          "North-East": "ಈಶಾನ್ಯ", "Nairutya-Vayavya": "ನೈಋತ್ಯ–ವಾಯವ್ಯ", "East-South": "ಪೂರ್ವ–ದಕ್ಷಿಣ", "Vayavya-Ishanya": "ವಾಯವ್ಯ–ಈಶಾನ್ಯ",
          "North-West": "ವಾಯವ್ಯ"}
_VK_EN = {"Ishanya-Agneya": "NE–SE", "West-North": "W–N", "Agneya-Nairutya": "SE–SW", "Nairutya-Vayavya": "SW–NW",
          "East-South": "E–S", "Vayavya-Ishanya": "NW–NE", "South-West": "SW", "North-East": "NE", "North-West": "NW"}


def vakra_table(lang="en"):
    m = _VK_KN if lang == "kn" else _VK_EN
    rows = []
    for i in range(12):
        h1 = (6 + i) % 24
        h2 = (h1 + 1) % 24
        rows.append({"day_hour": f"{h1:02d}:00–{h2:02d}:00", "day": m[VAKRA_DAY[i]],
                     "night_hour": f"{(h1 + 12) % 24:02d}:00–{(h2 + 12) % 24:02d}:00", "night": m[VAKRA_NIGHT[i]]})
    return rows


# ---- Same-star (ekanakshatra) and related marriage rules (book p.81) ----
EKA_GOOD = {3, 9, 21, 25, 26}
EKA_MID = {0, 4, 5, 6, 7, 10, 13, 16}
EKA_BAD = {2, 15}
EKA_PROHIBITED = {1, 8, 11, 12, 14, 17, 18, 19, 20, 22, 23, 24}
VARJYA_PAIRS = [(1, 2), (7, 8), (22, 23)]  # same-rasi pairs the book forbids


def same_star_rules(bride_moon: float, groom_moon: float, lang="en"):
    kn = lang == "kn"
    seg = 360 / 27
    bn, gn = int(bride_moon // seg), int(groom_moon // seg)
    bp, gp = int(bride_moon % seg // (seg / 4)), int(groom_moon % seg // (seg / 4))
    br, gr = int(bride_moon // 30), int(groom_moon // 30)
    out = []
    if bn == gn:
        grade = ("good" if bn in EKA_GOOD else "mid" if bn in EKA_MID else "bad" if bn in EKA_BAD else "no")
        txt = {"good": ("Same star: this star is considered good for a same-star match.", "ಒಂದೇ ನಕ್ಷತ್ರ: ಈ ನಕ್ಷತ್ರ ಏಕನಕ್ಷತ್ರ ವಿವಾಹಕ್ಕೆ ಉತ್ತಮ."),
               "mid": ("Same star: medium (madhyama) for a same-star match.", "ಒಂದೇ ನಕ್ಷತ್ರ: ಏಕನಕ್ಷತ್ರ ವಿವಾಹಕ್ಕೆ ಮಧ್ಯಮ."),
               "bad": ("Same star: inauspicious for a same-star match.", "ಒಂದೇ ನಕ್ಷತ್ರ: ಏಕನಕ್ಷತ್ರ ವಿವಾಹಕ್ಕೆ ಅಶುಭ."),
               "no": ("Same star: this star is firmly prohibited for a same-star match.", "ಒಂದೇ ನಕ್ಷತ್ರ: ಈ ನಕ್ಷತ್ರ ಏಕನಕ್ಷತ್ರ ವಿವಾಹಕ್ಕೆ ನಿಷಿದ್ಧ.")}[grade]
        out.append({"ok": grade in ("good", "mid"), "text": txt[1 if kn else 0]})
        if br == gr:
            ok = gp < bp
            out.append({"ok": ok, "text": ("Same star and sign: acceptable when the groom's pada is earlier than the bride's — " + ("it is." if ok else "it is not."))
                        if not kn else ("ಒಂದೇ ನಕ್ಷತ್ರ-ರಾಶಿ: ವರನ ಪಾದ ವಧುವಿನ ಪಾದಕ್ಕಿಂತ ಮೊದಲಿದ್ದರೆ ಶುಭ — " + ("ಹೌದು." if ok else "ಇಲ್ಲ."))})
        else:
            ok = (gr + 1) % 12 == br
            out.append({"ok": ok, "text": ("Same star, different signs: acceptable when the groom's sign comes just before the bride's — " + ("it does." if ok else "it does not."))
                        if not kn else ("ಒಂದೇ ನಕ್ಷತ್ರ, ಬೇರೆ ರಾಶಿ: ವರನ ರಾಶಿ ವಧುವಿನ ರಾಶಿಗಿಂತ ಮೊದಲಿದ್ದರೆ ಶುಭ — " + ("ಹೌದು." if ok else "ಇಲ್ಲ."))})
    if br == gr:
        for a, b in VARJYA_PAIRS:
            if {bn, gn} == {a, b}:
                out.append({"ok": False, "text": "Same sign with this star pair is prohibited in the book." if not kn else
                            "ಒಂದೇ ರಾಶಿಯಲ್ಲಿ ಈ ನಕ್ಷತ್ರ ಜೋಡಿ ನಿಷಿದ್ಧ."})
    return out


# ---- Vastu / house building (book p.83, generic part) ----
VASTU_HEAD = [  # (months en, months kn, direction en, direction kn)
    (["Bhadrapada", "Ashwayuja", "Kartika"], ["ಭಾದ್ರಪದ", "ಆಶ್ವಯುಜ", "ಕಾರ್ತಿಕ"], "East", "ಪೂರ್ವ"),
    (["Margashira", "Pushya", "Magha"], ["ಮಾರ್ಗಶಿರ", "ಪುಷ್ಯ", "ಮಾಘ"], "South", "ದಕ್ಷಿಣ"),
    (["Phalguna", "Chaitra", "Vaishakha"], ["ಫಾಲ್ಗುಣ", "ಚೈತ್ರ", "ವೈಶಾಖ"], "West", "ಪಶ್ಚಿಮ"),
    (["Jyeshtha", "Ashadha", "Shravana"], ["ಜ್ಯೇಷ್ಠ", "ಆಷಾಢ", "ಶ್ರಾವಣ"], "North", "ಉತ್ತರ"),
]
DOOR_BY_RASI = [  # birth rasi -> door direction (book method 4)
    (["Meena", "Vrischika", "Karka"], ["ಮೀನ", "ವೃಶ್ಚಿಕ", "ಕರ್ಕಾಟಕ"], "East", "ಪೂರ್ವ"),
    (["Tula", "Kumbha", "Vrishabha"], ["ತುಲಾ", "ಕುಂಭ", "ವೃಷಭ"], "West", "ಪಶ್ಚಿಮ"),
    (["Kanya", "Mithuna", "Makara"], ["ಕನ್ಯಾ", "ಮಿಥುನ", "ಮಕರ"], "South", "ದಕ್ಷಿಣ"),
    (["Mesha", "Simha", "Dhanus"], ["ಮೇಷ", "ಸಿಂಹ", "ಧನು"], "North", "ಉತ್ತರ"),
]


def vastu(lang="en"):
    k = 1 if lang == "kn" else 0
    head = [{"months": ", ".join(m[k] if False else (m_kn if k else m_en) for m_en, m_kn in zip(m[0], m[1])), "dir": m[2 + k]} for m in VASTU_HEAD]
    door = [{"rasis": ", ".join(r_kn if k else r_en for r_en, r_kn in zip(m[0], m[1])), "dir": m[2 + k]} for m in DOOR_BY_RASI]
    return {"head": head, "door_by_rasi": door}


# ---- Gowli (house-lizard) results, rows = direction, columns Sun..Sat (book p.83) ----
GOWLI_DIRS = [("East", "ಪೂರ್ವ"), ("South-East", "ಆಗ್ನೇಯ"), ("South", "ದಕ್ಷಿಣ"), ("South-West", "ನೈಋತ್ಯ"), ("West", "ಪಶ್ಚಿಮ"),
              ("North-West", "ವಾಯವ್ಯ"), ("North", "ಉತ್ತರ"), ("North-East", "ಈಶಾನ್ಯ"), ("Above", "ಊರ್ಧ್ವ"), ("Ground", "ಭೂಮಿ")]
_GOWLI = [  # (kn, en) per weekday
    [("ಭಯ", "Fear"), ("ಧನಲಾಭ", "Gain of wealth"), ("ಸಂಪತ್ಪ್ರಾಪ್ತಿ", "Gain of prosperity"), ("ಸಂತೋಷ", "Joy"), ("ಅಶುಭ", "Inauspicious"), ("ಶುಭವಾರ್ತಾ", "Good news"), ("ಬಹುವಾರ್ತಾ", "Plenty of news")],
    [("ಮೃತಿವಾರ್ತೆ", "News of a death"), ("ಕಲಹ", "Quarrel"), ("ಬಂಧುಲಾಭ", "Gain through relatives"), ("ಧನಲಾಭ", "Gain of wealth"), ("ಬಂಧುಸನ್ಮಾನ", "Honour from kin"), ("ಅಲಂಕಾರ", "Adornment"), ("ಗಂಧದ್ರವ್ಯಲಾಭ", "Gain of perfumes")],
    [("ಸುಖ", "Comfort"), ("ಆಮಿತ್ರಾಗಮನ", "Arrival of a visitor"), ("ದುಃಖವಾರ್ತಾ", "Sad news"), ("ವ್ಯಾಧಿ", "Illness"), ("ಧನಲಾಭ", "Gain of wealth"), ("ಬಂಧುದರ್ಶನ", "Meeting kin"), ("ರಾಜದರ್ಶನ", "Meeting an authority")],
    [("ಬಂಧುದರ್ಶನ", "Meeting kin"), ("ಹಾನಿವಾರ್ತೆ", "News of loss"), ("ಶತ್ರುಭಯ", "Fear of enemies"), ("ಬಂಧುಹಾನಿ", "Loss of kin"), ("ಸರ್ವಕಾರ್ಯಸಿದ್ಧಿ", "Success in all undertakings"), ("ಬಹುವಾರ್ತಾ", "Plenty of news"), ("ರೋಗಪ್ರಾಪ್ತಿ", "Illness")],
    [("ಕಲಹ", "Quarrel"), ("ಸಭಾಪ್ರವೇಶ", "Entry into an assembly"), ("ಕಾರ್ಯಸಿದ್ಧಿ", "Success in work"), ("ಭಯ", "Fear"), ("ಹಾನಿವಾರ್ತಾ", "News of loss"), ("ಸಂತೋಷ", "Joy"), ("ವಸ್ತ್ರಲಾಭ", "Gain of clothes")],
    [("ವಸ್ತ್ರಲಾಭ", "Gain of clothes"), ("ಅಮಂಗಳ", "Inauspicious"), ("ದೂರವಾರ್ತಾ", "News from afar"), ("ಅರ್ಥನಾಶ", "Loss of wealth"), ("ಶುಭವಾರ್ತಾ", "Good news"), ("ಗೃಹಕಲಹ", "Domestic quarrel"), ("ನವಸ್ತ್ರೀಸುಖ", "New companionship")],
    [("ಧನಲಾಭ", "Gain of wealth"), ("ವಸ್ತ್ರಲಾಭ", "Gain of clothes"), ("ಶತ್ರುಭಯ", "Fear of enemies"), ("ಸುಖ", "Comfort"), ("ಕಾರ್ಯಭಂಗ", "Work obstructed"), ("ಗೃಹವಾರ್ತಾ", "News of home"), ("ಪ್ರಿಯವಾರ್ತಾ", "Pleasant news")],
    [("ಲಾಭವಾರ್ತೆ", "News of gain"), ("ವಿವಾಹವಾರ್ತಾ", "News of a wedding"), ("ಪ್ರಯಾಣ", "Travel"), ("ಕಾರ್ಯಭಂಗ", "Work obstructed"), ("ಭೋಜನಸೌಖ್ಯ", "A good meal"), ("ಶತ್ರುಭಯ", "Fear of enemies"), ("ಚೋರಾಗಮನ", "Arrival of a thief")],
    [("ಜಯ", "Victory"), ("ಹಾನಿವಾರ್ತಾ", "News of loss"), ("ದೂರಪ್ರಯಾಣ", "Long journey"), ("ಶುಭವಾರ್ತಾ", "Good news"), ("ಕಲಹ", "Quarrel"), ("ವಸ್ತ್ರಲಾಭ", "Gain of clothes"), ("ಕಾರ್ಯಹಾನಿ", "Loss in work")],
    [("ಇಷ್ಟಾರ್ಥಸಿದ್ಧಿ", "Wish fulfilled"), ("ಐಶ್ವರ್ಯಪ್ರಾಪ್ತಿ", "Gain of riches"), ("ಧನಲಾಭ", "Gain of wealth"), ("ಐಶ್ವರ್ಯ", "Prosperity"), ("ಕಲಹ", "Quarrel"), ("ಸೂತಕಸ್ನಾನ", "Bath for sutaka (impurity)"), ("ಸರ್ವಕಾರ್ಯಸಿದ್ಧಿ", "Success in all undertakings")],
]


def gowli(lang="en"):
    k = 1 if lang == "kn" else 0
    return {"dirs": [d[k] for d in GOWLI_DIRS], "rows": [[c[1 - k] if False else (c[0] if k else c[1]) for c in r] for r in _GOWLI]}
