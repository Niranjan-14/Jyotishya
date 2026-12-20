"""Planet remedies from Brihat Parashara Hora Shastra ch. 84 (R. Santhanam's translation, Vol. 2, sl. 3-25), checked against the
page images (pp. 1004-1007): the idol metal, the colour of flowers and clothes, the number of mantra recitations, the havan wood,
the rice dish to feed Brahmins, and the gift in charity for each planet.  Rahu's dish is left out (the scan is unclear).
The deity and weekday are traditional practice, not from the chapter, and are marked as such in the app.
Counts are the book's table (Mars 11,000 read from the page image; the text layer misread it).  The mantra openings are those printed in the chapter."""

# planet: (metal_kn, metal_en, colour_kn, colour_en, count, wood_kn, wood_en, dish_kn, dish_en, gift_kn, gift_en,
#          deity_kn, deity_en, day_kn, day_en, avoid_kn, avoid_en)
R = {
 "Sun": ("ತಾಮ್ರ", "copper", "ಕೆಂಪು", "red", 7000, "ಎಕ್ಕ (ಅರ್ಕ)", "Arka (Aak)", "ಬೆಲ್ಲದ ಅನ್ನ", "rice cooked with jaggery", "ಕರುವಿನ ಸಹಿತ ಹಸು", "a cow with calf",
         "ಸೂರ್ಯ", "Surya", "ಭಾನುವಾರ", "Sunday", "ಅಹಂಕಾರ ಮತ್ತು ಅಧಿಕಾರಿಗಳೊಂದಿಗೆ ವಾಗ್ವಾದ", "ego clashes and arguments with those in authority"),
 "Moon": ("ಸ್ಫಟಿಕ", "crystal", "ಬಿಳಿ", "white", 11000, "ಮುತ್ತುಗ (ಪಲಾಶ)", "Palasha", "ಹಾಲಿನ ಪಾಯಸ ಅನ್ನ", "rice cooked in milk", "ಶಂಖ", "a conch",
          "ಚಂದ್ರ (ಶಿವ-ಪಾರ್ವತಿ)", "Chandra (Shiva-Parvati)", "ಸೋಮವಾರ", "Monday", "ತಡರಾತ್ರಿ ಎಚ್ಚರ ಮತ್ತು ಭಾವನೆಯ ಆತುರದ ನಿರ್ಧಾರ", "late nights and hasty decisions made on emotion"),
 "Mars": ("ಕೆಂಪು ಚಂದನ", "red sandalwood", "ಕೆಂಪು", "red", 11000, "ಖದಿರ", "Khadira", "ಹವಿಷ್ಯಾನ್ನ", "havishya (offering rice)", "ಎತ್ತು", "a bullock",
          "ಸುಬ್ರಹ್ಮಣ್ಯ (ಹನುಮಂತ)", "Subrahmanya (Hanuman)", "ಮಂಗಳವಾರ", "Tuesday", "ಜಗಳ, ಆತುರ ಮತ್ತು ಅಪಾಯಕಾರಿ ಸಾಹಸ", "quarrels, haste and risky ventures"),
 "Mercury": ("ಚಿನ್ನ", "gold", "ಹಸಿರು/ಹಳದಿ", "green or yellow", 9000, "ಉತ್ತರಾಣಿ (ಅಪಾಮಾರ್ಗ)", "Apamarga (Chirchiri)", "ಹಾಲಿನಲ್ಲಿ ಬೇಯಿಸಿದ ಭತ್ತದ ಅನ್ನ", "paddy-rice cooked in milk", "ಚಿನ್ನ", "gold",
          "ವಿಷ್ಣು", "Vishnu", "ಬುಧವಾರ", "Wednesday", "ಅಸತ್ಯ ಮಾತು ಮತ್ತು ಅಜಾಗರೂಕ ದಾಖಲೆ", "untrue speech and careless paperwork"),
 "Jupiter": ("ಚಿನ್ನ", "gold", "ಹಳದಿ", "yellow", 19000, "ಅರಳಿ (ಪಿಪ್ಪಲ)", "Pipal", "ಮೊಸರನ್ನ", "curd rice", "ವಸ್ತ್ರ", "robes",
             "ಗುರು (ದಕ್ಷಿಣಾಮೂರ್ತಿ, ರಾಘವೇಂದ್ರ)", "Guru (Dakshinamurthy, Raghavendra)", "ಗುರುವಾರ", "Thursday", "ಗುರು-ಹಿರಿಯರ ಅಗೌರವ", "disrespect to teachers and elders"),
 "Venus": ("ಬೆಳ್ಳಿ", "silver", "ಬಿಳಿ", "white", 16000, "ಅತ್ತಿ (ಔದುಂಬರ)", "Udumbara (Goolar)", "ತುಪ್ಪದ ಅನ್ನ", "rice with ghee", "ಕುದುರೆ", "a horse",
           "ಲಕ್ಷ್ಮಿ", "Lakshmi", "ಶುಕ್ರವಾರ", "Friday", "ಅತಿ ಭೋಗ ಮತ್ತು ಅತಿ ಖರ್ಚು", "over-indulgence and extravagance"),
 "Saturn": ("ಕಬ್ಬಿಣ", "iron", "ಕಪ್ಪು/ನೀಲಿ", "black or dark blue", 23000, "ಬನ್ನಿ (ಶಮೀ)", "Shami", "ಎಳ್ಳಿನ ಪುಡಿ ಬೆರೆಸಿದ ಅನ್ನ", "rice with powdered sesame", "ಕಪ್ಪು ಹಸು", "a black cow",
            "ಶನೈಶ್ಚರ (ಹನುಮಂತ, ವೆಂಕಟೇಶ್ವರ)", "Shani (Hanuman, Venkateshwara)", "ಶನಿವಾರ", "Saturday", "ಕಠಿಣ ಮಾತು, ಕರ್ತವ್ಯ ಮುಂದೂಡುವುದು ಮತ್ತು ಕೆಳಗಿನವರ ಮೇಲೆ ಒತ್ತಡ", "harsh speech, delaying duties and pressing those under you"),
 "Rahu": ("ಸೀಸ/ಗಾಜು", "glass", "ನೀಲಿ/ಕಪ್ಪು", "blue or black", 18000, "ದೂರ್ವಾ", "Durva grass", "", "", "ಕಬ್ಬಿಣದ ಆಯುಧಗಳು", "iron weapons",
          "ದುರ್ಗಾ", "Durga", "ಶನಿವಾರ ಅಥವಾ ಮಂಗಳವಾರ", "Saturday or Tuesday", "ಅಡ್ಡದಾರಿ, ವಂಚನೆ, ಮಾದಕ ವಸ್ತು ಮತ್ತು ಆತುರದ ಅಪಾಯ", "shortcuts, deceit, intoxicants and impulsive risks"),
 "Ketu": ("ಕಂಚು", "bell-metal", "ಹೊಗೆ ಬಣ್ಣ", "smoky grey", 17000, "ದರ್ಭೆ (ಕುಶ)", "Kusha grass", "ಖಿಚಡಿ", "khichdi (rice with mixed grains)", "ಆಡು", "a goat",
          "ಗಣಪತಿ", "Ganesha", "ಮಂಗಳವಾರ", "Tuesday", "ಅನಗತ್ಯ ವಾದ ಮತ್ತು ಸಾಧನೆಯ ಅಲಕ್ಷ್ಯ", "needless arguments and neglect of one's practice"),
}
MANTRA = {"Sun": "आकृष्णेन रजसा", "Moon": "इमं देवा असपत्नं", "Mars": "अग्निर्मूर्धा दिवः ककुत्", "Mercury": "उद्बुध्यस्वाग्ने",
          "Jupiter": "बृहस्पते अति यदर्यः", "Venus": "अन्नात् परिस्रुतो रसं", "Saturn": "शन्नो देवीरभीष्टये",
          "Rahu": "कया नश्चित्र आभुवत्", "Ketu": "केतुं कृण्वन्नकेतवे"}
for _k, _v in R.items():
    assert len(_v) == 17, _k


def table(lang="en"):
    i = 0 if lang == "kn" else 1
    out = {}
    for p, v in R.items():
        out[p] = {"metal": v[0 + i], "colour": v[2 + i], "count": v[4], "wood": v[5 + i], "dish": v[7 + i], "gift": v[9 + i],
                  "mantra": MANTRA[p], "deity": v[11 + i], "day": v[13 + i], "avoid": v[15 + i]}
    return out
