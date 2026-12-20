"""Navagraha remedies.  Primary source: the Ontikoppal panchanga (2025-26), 'Navagraha Vichara' table, back pages: samit, naivedya,
idol metal, flower, duration of the puja with sattvic food, day and nakshatra to start, name-japa and its daily count, and charity.
Second source: Brihat Parashara Hora Shastra ch. 84 (R. Santhanam, Vol. 2), shown only as a short 'BPHS' note where it differs or adds
(Vedic mantra opening and its recitation count).  Deity and 'avoid' lines are traditional wording, not from either book."""

# planet: kn/en pairs, in order: samit, food, metal, flower, vara, nakshatra, gift, nama, deity, avoid, bphs note
R = {
 "Sun": (("ಅಶ್ವತ್ಥ (ಅರಳಿ)", "Ashvattha (pipal)"), ("ಗುಡೋದನ / ಗೋಧೂಮಾನ್ನ / ಶಾಲ್ಯಾನ್ನ", "jaggery rice / wheat rice / white rice"), ("ತಾಮ್ರ", "copper"),
         ("ಕೆಂಪು ತಾವರೆ", "red lotus"), 7, ("ಭಾನುವಾರ", "Sunday"), ("ಹಸ್ತ", "Hasta"), ("ಕಪಿಲ ಧೇನು", "a tawny cow"), ("ಓಂ ಸೂರ್ಯಾಯ ನಮಃ", "Om Suryaya Namah"),
         ("ಸೂರ್ಯ", "Surya"), ("ಅಹಂಕಾರ ಮತ್ತು ಅಧಿಕಾರಿಗಳೊಂದಿಗೆ ವಾಗ್ವಾದ", "ego clashes and arguments with those in authority"),
         ("ಬೃಹತ್ ಪರಾಶರ: ಸಮಿತ್ ಎಕ್ಕ (ಅರ್ಕ); ಮಂತ್ರ ‘ಆಕೃಷ್ಣೇನ’ ೭೦೦೦", "BPHS: samit is Arka (aak); mantra Akrishnena, 7000")),
 "Moon": (("ಪಲಾಶ (ಮುತ್ತುಗ)", "Palasha"), ("ಹಾಲು ಪಾಯಸ", "milk payasa"), ("ಸ್ಫಟಿಕ", "crystal"), ("ಬಿಳಿ ತಾವರೆ", "white lotus"), 11, ("ಸೋಮವಾರ", "Monday"), ("ಚಿತ್ತಾ", "Chitta"),
          ("ಶಂಖ", "a conch"), ("ಓಂ ಚಂದ್ರಾಯ ನಮಃ", "Om Chandraya Namah"), ("ಚಂದ್ರ (ಶಿವ-ಪಾರ್ವತಿ)", "Chandra (Shiva-Parvati)"),
          ("ತಡರಾತ್ರಿ ಎಚ್ಚರ ಮತ್ತು ಭಾವನೆಯ ಆತುರದ ನಿರ್ಧಾರ", "late nights and hasty decisions made on emotion"), ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಇಮಂ ದೇವಾ’ ೧೧೦೦೦", "BPHS: mantra Imam Deva, 11000")),
 "Mars": (("ಖದಿರ (ಕಗ್ಗಲಿ)", "Khadira"), ("ಬೆಲ್ಲದನ್ನ / ಹವಿಸ್ಸು-ಗಂಜಿ / ಬಿಸಿಯದೇ ಮಾಡಿದ ಅನ್ನ", "jaggery rice / havis-ganji / freshly cooked rice"), ("ರಕ್ತಚಂದನ", "red sandalwood"),
          ("ಕೆಂಪು ಕಣಗಲೆ, ಕರವೀರ", "red kanagale, karavira"), 10, ("ಮಂಗಳವಾರ", "Tuesday"), ("ಸ್ವಾತಿ", "Swati"), ("ಗೂಳಿ (ಎತ್ತು)", "a bullock"), ("ಓಂ ಮಂಗಳಾಯ ನಮಃ", "Om Mangalaya Namah"),
          ("ಸುಬ್ರಹ್ಮಣ್ಯ (ಹನುಮಂತ)", "Subrahmanya (Hanuman)"), ("ಜಗಳ, ಆತುರ ಮತ್ತು ಅಪಾಯಕಾರಿ ಸಾಹಸ", "quarrels, haste and risky ventures"),
          ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಅಗ್ನಿರ್ಮೂರ್ಧಾ’; ಪುಸ್ತಕದ ಕೋಷ್ಟಕದಲ್ಲಿ ೧೧೦೦೦", "BPHS: mantra Agnirmurdha; its table prints 11000")),
 "Mercury": (("ಅಪಾಮಾರ್ಗ (ಉತ್ತರಣಿ)", "Apamarga"), ("ಹಾಲು ಖೋವಾ", "milk khova"), ("ಸುವರ್ಣ (ಚಿನ್ನ)", "gold"), ("ಜಾಜಿ ಹೂ", "jasmine"), 4, ("ಬುಧವಾರ", "Wednesday"), ("ವಿಶಾಖ", "Vishakha"),
             ("ಸುವರ್ಣ (ಚಿನ್ನ)", "gold"), ("ಓಂ ಬುಧಾಯ ನಮಃ", "Om Budhaya Namah"), ("ವಿಷ್ಣು", "Vishnu"), ("ಅಸತ್ಯ ಮಾತು ಮತ್ತು ಅಜಾಗರೂಕ ದಾಖಲೆ", "untrue speech and careless paperwork"),
             ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಉದ್ಬುಧ್ಯಸ್ವ’ ೯೦೦೦; ನೈವೇದ್ಯ ಹಾಲಿನಲ್ಲಿ ಭತ್ತದ ಅನ್ನ", "BPHS: mantra Udbudhyasva, 9000; food is paddy-rice in milk")),
 "Jupiter": (("ಅಶ್ವತ್ಥ (ಅರಳಿ)", "Ashvattha (pipal)"), ("ಮೊಸರನ್ನ", "curd rice"), ("ಸುವರ್ಣ (ಚಿನ್ನ)", "gold"), ("ಹಳದಿ ಸೇವಂತಿಗೆ", "yellow chrysanthemum"), 19, ("ಗುರುವಾರ", "Thursday"), ("ಅನೂರಾಧ", "Anuradha"),
             ("ಪೀತಾಂಬರ (ಹಳದಿ ವಸ್ತ್ರ)", "yellow cloth"), ("ಓಂ ಗುರವೇ ನಮಃ", "Om Gurave Namah"), ("ಗುರು (ದಕ್ಷಿಣಾಮೂರ್ತಿ, ರಾಘವೇಂದ್ರ)", "Guru (Dakshinamurthy, Raghavendra)"),
             ("ಗುರು-ಹಿರಿಯರ ಅಗೌರವ", "disrespect to teachers and elders"), ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಬೃಹಸ್ಪತೇ ಅತಿ’ ೧೯೦೦೦", "BPHS: mantra Brihaspate Ati, 19000")),
 "Venus": (("ಔದುಂಬರ (ಅತ್ತಿ)", "Udumbara (fig)"), ("ತುಪ್ಪದನ್ನ", "ghee rice"), ("ರಜತ (ಬೆಳ್ಳಿ)", "silver"), ("ಬಿಳಿ ತಾವರೆ", "white lotus"), 16, ("ಶುಕ್ರವಾರ", "Friday"), ("ಜ್ಯೇಷ್ಠಾ", "Jyeshtha"),
           ("ಶ್ವೇತಾಶ್ವ (ಬಿಳಿ ಕುದುರೆ)", "a white horse"), ("ಓಂ ಶುಕ್ರಾಯ ನಮಃ", "Om Shukraya Namah"), ("ಲಕ್ಷ್ಮಿ", "Lakshmi"), ("ಅತಿ ಭೋಗ ಮತ್ತು ಅತಿ ಖರ್ಚು", "over-indulgence and extravagance"),
           ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಅನ್ನಾತ್ ಪರಿಸ್ರುತೋ’ ೧೬೦೦೦", "BPHS: mantra Annat Parisruto, 16000")),
 "Saturn": (("ಶಮೀ (ಬನ್ನಿ)", "Shami"), ("ಎಳ್ಳು ಅಥವಾ ಉದ್ದಿನ ಅನ್ನ", "sesame or urad rice"), ("ಕಬ್ಬಿಣ", "iron"), ("ಶಂಖ ಹೂ", "shankha flower"), 23, ("ಶನಿವಾರ", "Saturday"), ("ಶುಕ್ಲ ಪ್ರತಿಪತ್", "Shukla Pratipat"),
            ("ಕೃಷ್ಣ ಧೇನು (ಕಪ್ಪು ಹಸು)", "a black cow"), ("ಓಂ ಶನೈಶ್ಚರಾಯ ನಮಃ", "Om Shanaishcharaya Namah"), ("ಶನೈಶ್ಚರ (ಹನುಮಂತ, ವೆಂಕಟೇಶ್ವರ)", "Shani (Hanuman, Venkateshwara)"),
            ("ಕಠಿಣ ಮಾತು, ಕರ್ತವ್ಯ ಮುಂದೂಡುವುದು ಮತ್ತು ಕೆಳಗಿನವರ ಮೇಲೆ ಒತ್ತಡ", "harsh speech, delaying duties and pressing those under you"), ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಶನ್ನೋ ದೇವೀ’ ೨೩೦೦೦", "BPHS: mantra Shanno Devi, 23000")),
 "Rahu": (("ದೂರ್ವಾ (ಗರಿಕೆ)", "Durva (grass)"), ("ಉದ್ದಿನ ಅನ್ನ", "urad rice"), ("ಸೀಸ", "lead"), ("ಮಂದಾರ", "mandara"), 18, ("ಅಮಾವಾಸ್ಯೆಯ ನಂತರ ಬರುವ ಮೊದಲ ಶನಿವಾರ", "the first Saturday after Amavasya"), ("", ""),
          ("ಆಯಃ (ಕಬ್ಬಿಣ)", "iron"), ("ಓಂ ರಾಹವೇ ನಮಃ", "Om Rahave Namah"), ("ದುರ್ಗಾ", "Durga"), ("ಅಡ್ಡದಾರಿ, ವಂಚನೆ, ಮಾದಕ ವಸ್ತು ಮತ್ತು ಆತುರದ ಅಪಾಯ", "shortcuts, deceit, intoxicants and impulsive risks"),
          ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಕಯಾ ನಶ್ಚಿತ್ರ’ ೧೮೦೦೦; ಪ್ರತಿಮೆ ‘ಗಾಜು’ ಎಂದು ಅನುವಾದ", "BPHS: mantra Kaya Nashchitra, 18000; the translation gives the idol as glass")),
 "Ketu": (("ಕುಶ (ದರ್ಭೆ)", "Kusha (darbha)"), ("ಚಿತ್ರಾನ್ನ (ಜೀರಿಗೆ ಅನ್ನ)", "chitranna (cumin rice)"), ("ಕಂಚು", "bell-metal"), ("ಕೆಂಪು ಕಣಗಲೆ", "red kanagale"), 17, ("ಮಂಗಳವಾರ", "Tuesday"), ("ಸ್ವಾತಿ", "Swati"),
          ("ಛಾಗಃ (ಆಡು)", "a goat"), ("ಓಂ ಕೇತವೇ ನಮಃ", "Om Ketave Namah"), ("ಗಣಪತಿ", "Ganesha"), ("ಅನಗತ್ಯ ವಾದ ಮತ್ತು ಸಾಧನೆಯ ಅಲಕ್ಷ್ಯ", "needless arguments and neglect of one's practice"),
          ("ಬೃಹತ್ ಪರಾಶರ: ಮಂತ್ರ ‘ಕೇತುಂ ಕೃಣ್ವನ್’ ೧೭೦೦೦; ನೈವೇದ್ಯ ಖಿಚಡಿ", "BPHS: mantra Ketum Krinvan, 17000; food is khichdi")),
}
for _k, _v in R.items():
    assert len(_v) == 12, _k


def table(lang="en"):
    i = 0 if lang == "kn" else 1
    o = {}
    for p, v in R.items():
        (sa, fo, me, fl, days, va, na, gi, nm, de, av, bp) = v
        o[p] = {"samit": sa[i], "food": fo[i], "metal": me[i], "flower": fl[i], "days": days, "vara": va[i], "nak": na[i], "gift": gi[i],
                "nama": nm[i], "japa": 1008, "deity": de[i], "avoid": av[i], "bphs": bp[i]}
    return o
