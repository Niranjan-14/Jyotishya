"""Results for the Moon's nakshatra from Brihat Jataka (Varahamihira; English translation with notes by
V. Subrahmanya Sastri), Adhyaya XVI, slokas 1-14, book pp.310-317.
Lines on disease are left out. Negative traits are shown as areas needing care. These are tendencies."""
import names as N

# (good kn, good en, care kn, care en), sloka, page
R = [
 (("ಆಭರಣ ಪ್ರಿಯ, ಸುಂದರ ರೂಪ, ಎಲ್ಲರ ಮೆಚ್ಚುಗೆ, ದಕ್ಷ ಮತ್ತು ಬುದ್ಧಿವಂತ", "fond of ornaments, pleasing appearance, liked by all, capable and intelligent"), None), 
 (("ಕೈಗೊಂಡ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸುವವನು, ಸತ್ಯವಂತ, ಚತುರ ಮತ್ತು ಸುಖಿ", "carries a purpose through to the end; truthful, clever and happy"), None),
 (("ತೇಜಸ್ವಿ ರೂಪ ಮತ್ತು ಕೀರ್ತಿ", "a radiant appearance and fame"), ("ಹೆಚ್ಚು ಆಹಾರ ಸೇವನೆ; ಪರರ ಸ್ತ್ರೀಯರ ಕಡೆ ಒಲವು", "heavy eating; a pull toward others' spouses")),
 (("ಸತ್ಯವಂತ, ಶುದ್ಧ, ಮಧುರ ಮಾತು, ಸ್ಥಿರ ಮನಸ್ಸು ಮತ್ತು ಸುಂದರ ರೂಪ", "truthful, pure, sweet-spoken, steady-minded, pleasing appearance"), None),
 (("ತೀಕ್ಷ್ಣ ಬುದ್ಧಿ, ವಾಕ್ಚತುರ, ಉದ್ಯಮಶೀಲ, ಧನವಂತ ಮತ್ತು ಭೋಗಪ್ರಿಯ", "sharp-witted, eloquent, industrious, wealthy and fond of pleasures"), ("ಚಂಚಲ ಮತ್ತು ಭೀರು ಸ್ವಭಾವ", "a fickle and timid nature")),
 (None, ("ವಿಶ್ವಾಸದ್ರೋಹ ಪ್ರವೃತ್ತಿ, ಅಹಂಕಾರ, ಕೃತಘ್ನತೆ, ಕುಚೇಷ್ಟೆ ಮತ್ತು ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "a tendency to betray trust, pride, ingratitude, mischief and a pull toward wrongful acts")),
 (("ಸಂಯಮ, ಸುಖ, ಸೌಮ್ಯ ಸ್ವಭಾವ ಮತ್ತು ಸಂತೃಪ್ತಿ", "self-control, happiness, an amiable nature and contentment"), ("ಮಂದ ಬುದ್ಧಿಯ ಪ್ರವೃತ್ತಿ", "a tendency to slowness of mind")),
 (("ಶಾಂತ ಮನಸ್ಸು, ಎಲ್ಲರ ಪ್ರೀತಿ, ವಿದ್ವತ್ತು, ಧನ ಮತ್ತು ಧರ್ಮಶೀಲತೆ", "a composed mind, liked by all, learned, wealthy and inclined to virtue"), None),
 (None, ("ಅಪ್ರಾಮಾಣಿಕತೆ, ಸಂಗ್ರಹ ಪ್ರವೃತ್ತಿ, ಕೃತಘ್ನತೆ ಮತ್ತು ವಂಚನೆಯ ಕಡೆ ಒಲವು", "insincerity, hoarding, ingratitude and a pull toward deceit")),
 (("ಧನವಂತ, ಅನೇಕ ಸೇವಕರು, ಭೋಗ, ದೇವತೆ ಮತ್ತು ಪಿತೃಗಳ ಪೂಜೆ, ಉದ್ಯಮಶೀಲ", "wealthy, many attendants, enjoyment, worship of the gods and ancestors, industrious"), None),
 (("ಮಧುರ ಮಾತು, ದಾನಶೀಲ, ತೇಜಸ್ವಿ ರೂಪ, ಸಂಚಾರ ಪ್ರಿಯ, ಒಡೆಯನಿಗೆ ನಿಷ್ಠೆ", "sweet speech, generous, bright appearance, fond of travel, loyal to his superior"), None),
 (("ಎಲ್ಲರ ಪ್ರೀತಿ, ತನ್ನ ವಿದ್ಯೆಯಿಂದ ಸಂಪಾದನೆ, ಭೋಗ ಮತ್ತು ಸುಖ", "loved by all, earns by his own learning, enjoyment and happiness"), None),
 (("ಉದ್ಯಮಶೀಲ", "industrious"), ("ನಿರ್ಲಜ್ಜತೆ, ಮದ್ಯ ಪ್ರಿಯತೆ, ಕರುಣೆಯ ಕೊರತೆ ಮತ್ತು ಪರರ ವಸ್ತುವಿನ ಕಡೆ ಒಲವು", "shamelessness, fondness for drink, little compassion and a pull toward others' belongings")),
 (("ಸುಂದರ ವಸ್ತ್ರ ಮತ್ತು ಹೂವುಗಳ ಪ್ರಿಯ, ಸುಂದರ ಕಣ್ಣು ಮತ್ತು ಅಂಗಗಳು", "fond of fine garments and flowers; beautiful eyes and limbs"), None),
 (("ವಿನಯ, ವ್ಯಾಪಾರದಲ್ಲಿ ಚತುರ, ದಯೆ, ಮಧುರ ಮಾತು ಮತ್ತು ಸದ್ಗುಣ", "modest, clever in trade, compassionate, sweet-spoken and virtuous"), None),
 (("ತೇಜಸ್ವಿ ರೂಪ ಮತ್ತು ಮಾತಿನಲ್ಲಿ ಚತುರ", "bright appearance and clever in speech"), ("ಅಸೂಯೆ, ಲೋಭ ಮತ್ತು ಜಗಳದ ಪ್ರವೃತ್ತಿ", "envy, greed and a quarrelsome streak")),
 (("ಸಿರಿವಂತ, ಪರ ಊರುಗಳಲ್ಲಿ ವಾಸ ಮತ್ತು ಸಂಚಾರ", "affluent, living and moving about in other places"), ("ಹಸಿವನ್ನು ಸಹಿಸದಿರುವುದು", "little endurance of hunger")),
 (("ಸಂತೃಪ್ತಿ ಮತ್ತು ಧರ್ಮಶೀಲತೆ", "contentment and virtue"), ("ಕಡಿಮೆ ಮಿತ್ರರು ಮತ್ತು ಅತಿ ಕೋಪ", "few friends and a quick temper")),
 (("ಧನ, ಸುಖ, ಸೌಮ್ಯ ಸ್ವಭಾವ ಮತ್ತು ದೃಢ ಮನಸ್ಸು", "wealth, happiness, a soft disposition and a firm mind"), ("ಅಭಿಮಾನ ಮತ್ತು ವೈಭವ ಜೀವನದ ಆಸೆ", "pride and a taste for luxury")),
 (("ಪ್ರೀತಿಯ ಪತ್ನಿ ಮತ್ತು ಸ್ನೇಹದಲ್ಲಿ ದೃಢತೆ", "an amiable wife and steadiness in friendship"), ("ಅಭಿಮಾನ", "pride")),
 (("ಅನೇಕ ಮಿತ್ರರು, ಕೃತಜ್ಞತೆ ಮತ್ತು ಸೌಮ್ಯ ಸ್ವಭಾವ", "many friends, gratitude and an amiable nature"), None),
 (("ವಿದ್ವತ್ತು, ಉದಾರ ಪತ್ನಿ, ಧನ ಮತ್ತು ಕೀರ್ತಿ", "learning, a generous-natured wife, wealth and fame"), None),
 (("ದಾನಶೀಲ, ಧನವಂತ, ಧೈರ್ಯ ಮತ್ತು ಸಂಗೀತ ಪ್ರೀತಿ", "generous, wealthy, courageous and fond of music"), ("ಲೋಭದ ಪ್ರವೃತ್ತಿ", "a streak of greed")),
 (("ಸತ್ಯವಂತ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಸಾಹಸಿ ಮತ್ತು ಸುಲಭವಾಗಿ ಬಗ್ಗದವನು", "truthful, wins over enemies, daring and not easily won over"), ("ಭಾಗ್ಯ ಏರಿಳಿತ", "fortune that runs uneven")),
 (("ಧನವಂತ ಮತ್ತು ಚತುರ", "wealthy and clever"), ("ದುಃಖದ ಕಾಲಗಳು, ಮನೆಯಲ್ಲಿ ಪತ್ನಿಯ ಇಚ್ಛೆಗೆ ಅಧೀನತೆ ಮತ್ತು ಜಿಪುಣತನ", "phases of distress, yielding to the spouse's will at home, and miserliness")),
 (("ವಾಕ್ಚತುರ, ಸುಖಿ, ಸಂತಾನ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ ಮತ್ತು ಧರ್ಮಶೀಲತೆ", "eloquent, happy, children, success over enemies and virtue"), None),
 (("ಸುಸಂಗತ ದೇಹ, ಎಲ್ಲರ ಪ್ರೀತಿ, ಧೈರ್ಯ, ಶುಚಿತ್ವ ಮತ್ತು ಧನ", "a well-formed body, liked by all, courage, cleanliness and wealth"), None),
]
SL = [(1, 310), (1, 310), (2, 311), (2, 311), (3, 311), (3, 311), (4, 312), (5, 312), (5, 312), (6, 313), (6, 313), (7, 313), (7, 313),
      (8, 314), (8, 314), (9, 314), (9, 314), (10, 314), (10, 315), (11, 315), (11, 315), (12, 315), (12, 315), (13, 316), (13, 316), (14, 316), (14, 317)]


def compute(lons, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    n = int(lons["Moon"] // (360 / 27)) % 27
    g, c = R[n]
    sl, pg = SL[n]
    return {"nakshatra": N.pick(N.NAK_EN, N.NAK_KN, n, lang),
            "good": g[i] if g else "", "care": c[i] if c else "",
            "source": f"{'ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ' if kn else 'Brihat Jataka Ch.'} XVI, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"}
