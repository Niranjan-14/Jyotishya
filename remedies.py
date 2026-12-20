"""Traditional Navagraha upasana: the deity, day, mantra, charity and conduct usually advised for each planet's period.
This is general traditional practice (the graha-shanti tradition), not a verse tied to one chart; it is offered as
gentle, safe observances only (worship, chanting, charity, conduct).  No gemstones, no rituals that need a priest."""

R = {
 "Sun": ("ಸೂರ್ಯ (ಆದಿತ್ಯ)", "Surya (Aditya)", "ಭಾನುವಾರ", "Sunday", "ಓಂ ಸೂರ್ಯಾಯ ನಮಃ", "Om Suryaya Namah", "ಗೋಧಿ, ಬೆಲ್ಲ", "wheat, jaggery",
         "ಬೆಳಗ್ಗೆ ಸೂರ್ಯನಿಗೆ ಅರ್ಘ್ಯ ಅಥವಾ ಆದಿತ್ಯ ಹೃದಯ ಪಠಣ; ತಂದೆ ಮತ್ತು ಹಿರಿಯರನ್ನು ಗೌರವಿಸಿ", "offer water to the Sun at dawn or recite Aditya Hridayam; honour father and elders",
         "ಅಹಂಕಾರ ಮತ್ತು ಅಧಿಕಾರಿಗಳೊಂದಿಗೆ ವಾಗ್ವಾದ", "ego clashes and arguments with those in authority"),
 "Moon": ("ಚಂದ್ರ (ಶಿವ-ಪಾರ್ವತಿ)", "Chandra (Shiva-Parvati)", "ಸೋಮವಾರ", "Monday", "ಓಂ ಚಂದ್ರಾಯ ನಮಃ", "Om Chandraya Namah", "ಅಕ್ಕಿ, ಹಾಲು, ಬಿಳಿ ವಸ್ತ್ರ", "rice, milk, white cloth",
          "ಸೋಮವಾರ ಶಿವನಿಗೆ ಅಭಿಷೇಕ ಅಥವಾ ಪ್ರಾರ್ಥನೆ; ತಾಯಿಯ ಸೇವೆ; ಮನಸ್ಸಿಗೆ ಶಾಂತಿ ಧ್ಯಾನ", "worship Shiva on Mondays; serve the mother; calm the mind with meditation",
          "ತಡರಾತ್ರಿ ಎಚ್ಚರ ಮತ್ತು ಭಾವನೆಯ ಆತುರದ ನಿರ್ಧಾರ", "late nights and hasty decisions made on emotion"),
 "Mars": ("ಸುಬ್ರಹ್ಮಣ್ಯ (ಹನುಮಂತ)", "Subrahmanya (Hanuman)", "ಮಂಗಳವಾರ", "Tuesday", "ಓಂ ಅಂಗಾರಕಾಯ ನಮಃ", "Om Angarakaya Namah", "ತೊಗರಿ ಬೇಳೆ, ಬೆಲ್ಲ", "toor dal, jaggery",
          "ಮಂಗಳವಾರ ಸುಬ್ರಹ್ಮಣ್ಯ ಅಥವಾ ಹನುಮಂತನ ಪೂಜೆ; ಸಹೋದರರೊಂದಿಗೆ ಸಾಮರಸ್ಯ", "worship Subrahmanya or Hanuman on Tuesdays; keep harmony with siblings",
          "ಜಗಳ, ಆತುರ ಮತ್ತು ಅಪಾಯಕಾರಿ ಸಾಹಸ", "quarrels, haste and risky ventures"),
 "Mercury": ("ವಿಷ್ಣು", "Vishnu", "ಬುಧವಾರ", "Wednesday", "ಓಂ ಬುಧಾಯ ನಮಃ", "Om Budhaya Namah", "ಹೆಸರುಕಾಳು, ಹಸಿರು ವಸ್ತ್ರ", "green gram, green cloth",
          "ಬುಧವಾರ ವಿಷ್ಣು ಸಹಸ್ರನಾಮ ಅಥವಾ ವಿಷ್ಣು ಪೂಜೆ; ದಾಖಲೆ ಮತ್ತು ಲೆಕ್ಕಪತ್ರ ಸರಿಯಾಗಿಡಿ", "Vishnu worship or Vishnu Sahasranama on Wednesdays; keep papers and accounts in order",
          "ಅಸತ್ಯ ಮಾತು ಮತ್ತು ಅಜಾಗರೂಕ ದಾಖಲೆ", "untrue speech and careless paperwork"),
 "Jupiter": ("ಗುರು (ದಕ್ಷಿಣಾಮೂರ್ತಿ, ರಾಘವೇಂದ್ರ)", "Guru (Dakshinamurthy, Raghavendra)", "ಗುರುವಾರ", "Thursday", "ಓಂ ಗುರವೇ ನಮಃ", "Om Gurave Namah", "ಕಡಲೆ ಬೇಳೆ, ಅರಿಶಿನ, ಹಳದಿ ವಸ್ತ್ರ", "chana dal, turmeric, yellow cloth",
             "ಗುರುವಾರ ಗುರು ದರ್ಶನ ಅಥವಾ ಪೂಜೆ; ಹಿರಿಯರು ಮತ್ತು ಗುರುಗಳ ಸೇವೆ; ವಿದ್ಯಾದಾನ", "visit or worship a guru on Thursdays; serve teachers and elders; support learning",
             "ಗುರು-ಹಿರಿಯರ ಅಗೌರವ", "disrespect to teachers and elders"),
 "Venus": ("ಲಕ್ಷ್ಮಿ", "Lakshmi", "ಶುಕ್ರವಾರ", "Friday", "ಓಂ ಶುಕ್ರಾಯ ನಮಃ", "Om Shukraya Namah", "ಅಕ್ಕಿ, ಸಕ್ಕರೆ, ಬಿಳಿ ಹೂ", "rice, sugar, white flowers",
           "ಶುಕ್ರವಾರ ಲಕ್ಷ್ಮಿ ಪೂಜೆ; ಮನೆಯ ಸ್ವಚ್ಛತೆ ಮತ್ತು ಪತ್ನಿ/ಮಹಿಳೆಯರಿಗೆ ಗೌರವ", "worship Lakshmi on Fridays; keep the home clean and honour the women of the family",
           "ಅತಿ ಭೋಗ ಮತ್ತು ಅತಿ ಖರ್ಚು", "over-indulgence and extravagance"),
 "Saturn": ("ಶನೈಶ್ಚರ (ಹನುಮಂತ, ವೆಂಕಟೇಶ್ವರ)", "Shani (Hanuman, Venkateshwara)", "ಶನಿವಾರ", "Saturday", "ಓಂ ಶನೈಶ್ಚರಾಯ ನಮಃ", "Om Shanaishcharaya Namah", "ಎಳ್ಳು, ಕಪ್ಪು ವಸ್ತ್ರ, ಎಣ್ಣೆ", "sesame, black cloth, oil",
            "ಶನಿವಾರ ಹನುಮಂತ ಅಥವಾ ವೆಂಕಟೇಶ್ವರ ಪೂಜೆ; ಕೆಲಸಗಾರರು ಮತ್ತು ಅಶಕ್ತರಿಗೆ ಸಹಾಯ", "worship Hanuman or Venkateshwara on Saturdays; help workers and the needy",
            "ಕಠಿಣ ಮಾತು, ಕರ್ತವ್ಯ ಮುಂದೂಡುವುದು ಮತ್ತು ಕೆಳಗಿನವರ ಮೇಲೆ ಒತ್ತಡ", "harsh speech, delaying duties and pressing those under you"),
 "Rahu": ("ದುರ್ಗಾ", "Durga", "ಶನಿವಾರ ಅಥವಾ ಮಂಗಳವಾರ", "Saturday or Tuesday", "ಓಂ ರಾಹವೇ ನಮಃ", "Om Rahave Namah", "ಉದ್ದಿನ ಬೇಳೆ, ನೀಲಿ ವಸ್ತ್ರ", "urad dal, blue cloth",
          "ದುರ್ಗಾ ಪೂಜೆ ಅಥವಾ ದುರ್ಗಾ ಸ್ತುತಿ; ಸರಳ ಮತ್ತು ಶಿಸ್ತಿನ ದಿನಚರಿ", "Durga worship or a Durga stotra; a simple and disciplined routine",
          "ಅಡ್ಡದಾರಿ, ವಂಚನೆ, ಮಾದಕ ವಸ್ತು ಮತ್ತು ಆತುರದ ಅಪಾಯ", "shortcuts, deceit, intoxicants and impulsive risks"),
 "Ketu": ("ಗಣಪತಿ", "Ganesha", "ಮಂಗಳವಾರ", "Tuesday", "ಓಂ ಕೇತವೇ ನಮಃ", "Om Ketave Namah", "ಎಳ್ಳು, ಕಂಬಳಿ", "sesame, a blanket",
          "ಗಣಪತಿ ಪೂಜೆ ಮತ್ತು ಜಪ-ಧ್ಯಾನ; ಏಕಾಂತದಲ್ಲಿ ಸ್ವಲ್ಪ ಸಮಯ", "Ganesha worship, japa and meditation; some quiet time each day",
          "ಅನಗತ್ಯ ವಾದ ಮತ್ತು ಸಾಧನೆಯ ಅಲಕ್ಷ್ಯ", "needless arguments and neglect of one's practice"),
}
KEYS = ("deity", "day", "mantra", "dana", "do", "avoid")


def table(lang="en"):
    i = 0 if lang == "kn" else 1
    out = {}
    for p, v in R.items():
        out[p] = {"deity": v[0 + i], "day": v[2 + i], "mantra": v[4 + i], "dana": v[6 + i], "do": v[8 + i], "avoid": v[10 + i]}
    return out
