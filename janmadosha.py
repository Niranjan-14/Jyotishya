"""Birth-time doshas and their shanti rites: Brihat Parashara Hora Shastra ch. 86-94 (R. Santhanam, Vol. 2, pp. 1010-1035).
Checked from the birth Sun and Moon: Amavasya (86), Krishna Chaturdashi by sixths (87), Bhadra/Vishti karana and the yogas
Vajra, Vyatipata, Parigha (88), Tithi, Nakshatra and Jyeshtha-Moola Gandanta (92, 94) and Abhukta Moola (93).
Not checked: birth in a relative's nakshatra, at Sankranti or in an eclipse, Lagna Gandanta, a daughter after three sons.
Only the dosha and its rite are shown; the book's lines on harm to relatives are left out.  Ghatika limits are taken as fractions of
a nakshatra or tithi (2/60), so a birth close to the edge is only approximate."""
NAK = 360 / 27
KN = "ಸಾರಾವಳಿ"  # unused


def _t(lang):
    return 0 if lang == "kn" else 1


D = {
 "amav": ("ಅಮಾವಾಸ್ಯೆ ಜನನ", "Birth on Amavasya", "೮೬", "86",
          "ಕಲಶದಲ್ಲಿ ಅತ್ತಿ, ಆಲ, ಅರಳಿ, ಮಾವು, ಬೇವಿನ ಎಲೆ ಹಾಕಿ ನೈಋತ್ಯದಲ್ಲಿ ಸ್ಥಾಪಿಸಿ; ಚಿನ್ನದ ಸೂರ್ಯ ಮತ್ತು ಬೆಳ್ಳಿಯ ಚಂದ್ರನ ಪ್ರತಿಮೆ ಪೂಜೆ; ಸೂರ್ಯ-ಚಂದ್ರ ಮಂತ್ರದಿಂದ ೧೦೮ ಅಥವಾ ೨೮ ಆಹುತಿಯ ಹೋಮ; ಕಲಶ ಜಲವನ್ನು ಮಗು ಮತ್ತು ತಂದೆ-ತಾಯಿಯ ಮೇಲೆ ಪ್ರೋಕ್ಷಿಸಿ; ಚಿನ್ನ, ಬೆಳ್ಳಿ, ಕಪ್ಪು ಹಸು ದಾನ ಮತ್ತು ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
          "Set a kalash with leaves of the five sacred trees (gular, banyan, pipal, mango, neem) in the south-west; worship a gold Sun and a silver Moon; havan with 108 or 28 oblations to Sun and Moon mantras; sprinkle the kalash water on the child and parents; give gold, silver and a black cow in charity and feed Brahmins"),
 "kc": ("ಕೃಷ್ಣ ಚತುರ್ದಶಿ ಜನನ (ಭಾಗ {n}/೬)", "Birth on Krishna Chaturdashi (part {n} of 6)", "೮೭", "87",
        "ಶಿವನ ಚಿನ್ನದ ಪ್ರತಿಮೆ (ಬಿಳಿ ಮಾಲೆ, ಮೂರು ಕಣ್ಣು, ಬಿಳಿ ವಸ್ತ್ರ) ಪೂಜೆ; ಈಶಾನ್ಯದಲ್ಲಿ ಕಲಶ ಮತ್ತು ನವಗ್ರಹ ಪೂಜೆ; ತುಪ್ಪ, ಎಳ್ಳು, ಉದ್ದು, ಸಾಸಿವೆ ಮತ್ತು ಅರಳಿ, ಪ್ಲಕ್ಷ, ಪಲಾಶ, ಖದಿರ ಸಮಿತ್ತುಗಳಿಂದ ನವಗ್ರಹಕ್ಕೆ ೧೦೮ ಅಥವಾ ೨೮ ಆಹುತಿ; ಕಲಶ ಜಲ ಪ್ರೋಕ್ಷಣೆ; ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
        "Worship a gold Shiva (white garland, three eyes, white robes); kalash in the north-east with the nine planets; havan with ghee, sesame, urad, mustard and pipal, plaksha, palasha and khadira wood, 108 or 28 oblations to each planet; sprinkle the kalash water; feed Brahmins"),
 "bhadra": ("ಭದ್ರಾ (ವಿಷ್ಟಿ) ಕರಣ ಜನನ", "Birth in Bhadra (Vishti) karana", "೮೮", "88",
            "ಅದೇ ಯೋಗ-ಕರಣ ಮತ್ತೆ ಬರುವ ದಿನ: ಶುಭ ದಿನದಲ್ಲಿ ವಿಷ್ಣು ಮತ್ತು ದೇವತೆಗಳ ಪೂಜೆ ಮತ್ತು ಜಪ; ವಿಷ್ಣು ಮಂತ್ರದಿಂದ ೧೦೮ ಆಹುತಿಯ ಹೋಮ; ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
            "On a day when the same karana or yoga recurs: worship Vishnu and the deities with japa on an auspicious day; havan with 108 oblations to the Vishnu mantra; feed Brahmins"),
 "yoga": ("{y} ಯೋಗದ ಜನನ", "Birth in {y} yoga", "೮೮", "88",
          "ಅದೇ ಯೋಗ ಮತ್ತೆ ಬರುವ ದಿನ: ವಿಷ್ಣು ಮತ್ತು ದೇವತೆಗಳ ಪೂಜೆ ಮತ್ತು ಜಪ; ವಿಷ್ಣು ಮಂತ್ರದಿಂದ ೧೦೮ ಆಹುತಿಯ ಹೋಮ; ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
          "On a day when the same yoga recurs: worship Vishnu and the deities with japa; havan with 108 oblations to the Vishnu mantra; feed Brahmins"),
 "tg": ("ತಿಥಿ ಗಂಡಾಂತ", "Tithi Gandanta", "೯೨", "92",
        "ತಂದೆ ಶುಭ ದಿನ ಬೆಳಗ್ಗೆ ಮಾತ್ರ ಮಗುವನ್ನು ನೋಡಬೇಕು; ಎತ್ತಿನ ದಾನ; ತಿಥಿ ದೇವತೆಯ ಚಿನ್ನದ ಪ್ರತಿಮೆ (೧೬, ೮ ಅಥವಾ ೪ ಮಾಷ) ಕಲಶ ಪೂಜೆ, ಹೋಮ, ಅಭಿಷೇಕ; ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
        "The father should see the child only on an auspicious morning after the rites; give a bullock; worship a gold idol (16, 8 or 4 masha) of the tithi deity on a kalash, havan and abhisheka; feed Brahmins"),
 "ng": ("ನಕ್ಷತ್ರ ಗಂಡಾಂತ ({n})", "Nakshatra Gandanta ({n})", "೯೨, ೯೪", "92, 94",
        "ಕರುವಿನ ಸಹಿತ ಹಸು ದಾನ; ನಕ್ಷತ್ರ ದೇವತೆಯ ಚಿನ್ನದ ಪ್ರತಿಮೆ ಕಲಶ ಪೂಜೆ, ಹೋಮ, ಅಭಿಷೇಕ; ಜ್ಯೇಷ್ಠಾ-ಮೂಲ ಮತ್ತು ಆಶ್ಲೇಷಾ-ಮಘಾ ಗಂಡಾಂತಕ್ಕೆ ೩ ಹಸು, ರೇವತಿ-ಅಶ್ವಿನಿಗೆ ೨ ಹಸು (ಹಸು ಸಿಗದಿದ್ದರೆ ಅದರ ಮೌಲ್ಯ ಹಣ); ಬ್ರಾಹ್ಮಣ ಭೋಜನ",
        "Give a cow with calf; worship a gold idol of the nakshatra deity on a kalash with havan and abhisheka; 3 cows for the Jyeshtha–Moola and Ashlesha–Magha gandantas and 2 cows for Revati–Ashwini (or their value in cash if cows are not available); feed Brahmins"),
 "abh": ("ಅಭುಕ್ತ ಮೂಲ", "Abhukta Moola", "೯೩", "93",
         "ಹುಟ್ಟಿದ ೧೨ನೇ ದಿನದ ನಂತರ ಶುಭ ದಿನ ಅಥವಾ ಮುಂದಿನ ಜನ್ಮ ನಕ್ಷತ್ರ ದಿನ: ಪಂಚಗವ್ಯ ಕಲಶ, ನೈಋತಿಯ ಚಿನ್ನದ ಪ್ರತಿಮೆ (೧೬, ೮ ಅಥವಾ ೪ ಮಾಷ) ಪೂಜೆ; ಇಂದ್ರ ಮತ್ತು ಜಲ ದೇವತೆಯ ಪೂಜೆ; ಹೋಮ; ಮೃತ್ಯುಂಜಯ ಜಪ; ಕರುವಿನ ಸಹಿತ ಹಸು ದಾನ; ತಂದೆ-ತಾಯಿ ತುಪ್ಪದಲ್ಲಿ ಮಗುವಿನ ಪ್ರತಿಬಿಂಬ ನೋಡುವುದು",
         "After the 12th day, on an auspicious day or the next birth-nakshatra day: a panchagavya kalash, worship of a gold Nirriti (Rakshasa) idol of 16, 8 or 4 masha, worship of Indra and Jala, havan, Mrityunjaya japa, a cow with calf in charity, and the parents seeing the child's reflection in ghee"),
}
YOGA = {15: ("ವಜ್ರ", "Vajra"), 17: ("ವ್ಯತೀಪಾತ", "Vyatipata"), 19: ("ಪರಿಘ", "Parigha")}
NAKN = {0: ("ಅಶ್ವಿನಿ", "Ashwini"), 8: ("ಆಶ್ಲೇಷಾ", "Ashlesha"), 9: ("ಮಘಾ", "Magha"), 17: ("ಜ್ಯೇಷ್ಠಾ", "Jyeshtha"), 18: ("ಮೂಲ", "Moola"), 26: ("ರೇವತಿ", "Revati")}


def compute(lons, lang="en"):
    i = _t(lang)
    sun, moon = lons["Sun"], lons["Moon"]
    el = (moon - sun) % 360
    t = int(el // 12) + 1
    frac = (el % 12) / 12
    out = []

    def add(k, **fmt):
        d = D[k]
        out.append({"key": k, "title": d[i].format(**fmt), "rite": d[4 + i], "source": ("ಬೃಹತ್ ಪರಾಶರ ಅಧ್ಯಾಯ " if i == 0 else "Brihat Parashara Ch. ") + d[2 + i]})
    if t == 30:
        add("amav")
    if t == 29:
        part = int(frac * 6) + 1
        if part >= 2:
            add("kc", n=(str(part) if i else "೨೩೪೫೬"[part - 2]))
    n = int(el // 6)
    if 1 <= n <= 56 and (n - 1) % 7 == 6:
        add("bhadra")
    y = int(((sun + moon) % 360) // (360 / 27)) + 1
    if y in YOGA:
        add("yoga", y=YOGA[y][i])
    tg = (t in (5, 10, 15, 20, 25, 30) and frac >= 58 / 60) or (t in (1, 6, 11, 16, 21, 26) and frac < 2 / 60)
    if tg:
        add("tg")
    ni = int(moon // NAK)
    pos = moon % NAK
    if (ni in (8, 17, 26) and pos >= NAK * 58 / 60) or (ni in (9, 18, 0) and pos < NAK * 2 / 60):
        add("ng", n=NAKN[ni][i])
    if (ni == 17 and pos >= NAK * 54 / 60) or (ni == 18 and pos < NAK * 8 / 60):
        add("abh")
    return out
