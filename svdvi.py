"""Saravali (Kalyana Varma; R. Santhanam, Vol. 2), ch. 31 "Two planets in angles", sl.2-86.
For each of the 21 pairs, the result when both planets stand together in the Lagna, the 4th, the 7th or the 10th.
Re-worded as tendencies; the book's lines on death, killing, short life, loss of a spouse or children and similar are left out.
sl.46: the Moon with benefics always does good; with Mars or Saturn it is inauspicious, except in the 10th."""
import yogas as Y
from dashaphala import KN as PKN

SRC = ("ಸಾರಾವಳಿ ಅಧ್ಯಾಯ ೩೧", "Saravali Ch. 31")
S, Mo, Ma, Me, Ju, Ve, Sa = "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"
E = ("", "", "", "")
# pair: (sloka_start, [Lagna, 4th, 7th, 10th]) ; each (good_kn, good_en, care_kn, care_en)
P = {
 (S, Mo): (2, [
   E[:2] + ("ಪೋಷಕರ ಬಗ್ಗೆ ಚಿಂತೆ, ಗೌರವ ಮತ್ತು ಧನದ ಕೊರತೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "worry about parents and a lean to lack of honour and means"),
   E[:2] + ("ಬಂಧುಗಳಿಂದ ದೂರ, ಸುಖ ಮತ್ತು ಧನ ಕೊರತೆ, ವಿದ್ಯೆಯಲ್ಲಿ ಹಿನ್ನಡೆ — ಎಚ್ಚರ", "distance from relatives, less ease and means, and slow learning"),
   E[:2] + ("ಮಿತ್ರರ ಕೊರತೆ ಮತ್ತು ಸ್ತ್ರೀಯರಿಂದ ಅವಮಾನದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "few friends and a lean to being slighted by women"),
   ("ಸುಂದರ ಶರೀರ, ಸೇನಾಧಿಪತ್ಯ, ರಜೋಗುಣ", "a fine physique, command of an army and a passionate nature", "ಕಠಿಣ ಮತ್ತು ವಕ್ರ ಸ್ವಭಾವ — ಎಚ್ಚರ", "a hard and crooked streak")]),
 (S, Ma): (6, [
   ("ಯುದ್ಧದಲ್ಲಿ ಧೈರ್ಯ", "boldness in contest", "ಪಿತ್ತ ಪ್ರಕೃತಿ, ಕೋಪ, ಶರೀರಕ್ಕೆ ಗಾಯ, ಕ್ರೌರ್ಯ — ಎಚ್ಚರ", "a bilious build, short temper, bodily injury and harshness"),
   E[:2] + ("ಬಂಧುಗಳು ಮತ್ತು ಧನದ ಕೊರತೆ, ಚಂಚಲ ಮನಸ್ಸು — ಎಚ್ಚರ", "fewer relatives and means and an agitated mind"),
   ("ವಿದೇಶ ಸಂಚಾರದಲ್ಲಿ ಆಸಕ್ತಿ", "a liking for moving in foreign places", "ಪತ್ನಿಯಿಂದ ಅಂತರ ಮತ್ತು ಸ್ತ್ರೀಯರಿಂದ ಅವಮಾನ — ಎಚ್ಚರ", "distance from the spouse and slights over women"),
   E[:2] + ("ಕಾರ್ಯಗಳಲ್ಲಿ ವಿಫಲತೆ, ಅಧೀನ ಸ್ಥಾನ, ಸದಾ ಅಸಮಾಧಾನ — ಎಚ್ಚರ", "setbacks in undertakings, a subordinate post and constant distress")]),
 (S, Me): (10, [
   ("ಅತಿ ವಿದ್ಯಾವಂತ, ವಾಕ್ಪಟು, ಸಾಹಸ ಪ್ರಿಯ, ಜ್ಞಾನಿ", "very learned and a good speaker, fond of adventure and wise", "ಕಠಿಣ ಅಂಗಗಳು", "a rugged frame"),
   ("ಅರಸನಂತೆ ಗೌರವ, ಕೀರ್ತಿ, ಮಾತಿಗೆ ನಿಷ್ಠೆ, ಕುಬೇರನಂತಹ ಸಂಪತ್ತು, ದೃಢ ಶರೀರ", "a ruler-like standing, fame, keeping one's word and great wealth", E[3]),
   ("ಸಾಹಸ ಮತ್ತು ವಿದೇಶ ಸಂಚಾರ", "an adventurous streak", "ಮಾತಿಗೆ ತಪ್ಪುವುದು, ಜಿಪುಣತನ, ಕಳ್ಳತನದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "going back on one's word, miserliness and a lean to dishonesty"),
   ("ಜಗತ್ತಿನಲ್ಲಿ ಕೀರ್ತಿ, ಆನೆ-ಕುದುರೆ, ಅರಸನಂತಹ ಸ್ಥಾನ (ಇವರಲ್ಲಿ ಯಾರೂ ನೀಚದಲ್ಲಿಲ್ಲದಿದ್ದರೆ)", "wide fame, wealth and a ruler-like standing, provided neither is debilitated", "")]),
 (S, Ju): (14, [
   ("ಧರ್ಮನಿಷ್ಠ, ಮಂತ್ರಿ ಅಥವಾ ಸೇನಾಧಿಪ, ವಿದ್ಯೆ, ಧನ, ಸುಖ, ಕೀರ್ತಿ", "virtuous, a minister or army chief, with learning, wealth, comforts and fame", ""),
   ("ವೇದ, ನ್ಯಾಯ, ಕಾವ್ಯದಲ್ಲಿ ಆಸಕ್ತಿ, ವಾಕ್ಚತುರ, ಭಾಗ್ಯ, ಸೇವಕರು", "an interest in the Vedas, law and poetry, eloquence, good fortune and attendants", ""),
   ("ಚಿನ್ನ, ಮಾಣಿಕ್ಯ, ಬೆಳ್ಳಿ, ಮುತ್ತು, ದೋಷರಹಿತ ಶರೀರ", "gold, rubies, silver, pearls and a sound body", "ತಂದೆಯೊಂದಿಗೆ ಮನಸ್ತಾಪ ಮತ್ತು ಕಾಮ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "friction with the father and a lean to passion"),
   ("ಕೀರ್ತಿ, ಸುಖ, ಗೌರವ, ಧನ, ಅರಸನ ಸ್ಥಾನ", "fame, happiness, honour, wealth and a ruler-like standing", "")]),
 (S, Ve): (18, [
   E[:2] + ("ಜಗಳ, ಅಸಭ್ಯತೆ, ಕೆಟ್ಟ ನಡತೆ, ಧನ ಮತ್ತು ಸ್ತ್ರೀ ಸುಖದ ಕೊರತೆ — ಎಚ್ಚರ", "quarrels, immodesty, poor conduct and a lack of means and companionship"),
   E[:2] + ("ಇತರರ ಸೇವೆ, ದ್ವೇಷ ಭಾವ, ಧನ ಕೊರತೆ — ಎಚ್ಚರ", "serving others, resentment and a shortage of means"),
   E[:2] + ("ಸ್ತ್ರೀಯರಿಂದ ಅವಮಾನ, ಧನ ಕೊರತೆ, ಬೆಟ್ಟ-ಕಾಡಿನಲ್ಲಿ ಅಲೆದಾಟ — ಎಚ್ಚರ", "slights from women, shortage of means and wandering in hills and forests"),
   ("ವ್ಯಾಪಾರ, ಅರಸನ ಮಂತ್ರಿ, ಶಾಸ್ತ್ರ-ಕಲೆಗಳಲ್ಲಿ ಕುಶಲ, ಧನ-ವಾಹನ ಸುಖ", "trade, a king's minister, skill in the shastras and arts, wealth and conveyances", "")]),
 (S, Sa): (22, [
   E[:2] + ("ನಡತೆ ಮತ್ತು ವೃತ್ತಿಯಲ್ಲಿ ಶಿಸ್ತು ಹಾಗೂ ಶುಚಿತ್ವಕ್ಕೆ ಗಮನ ಬೇಕು — ಎಚ್ಚರ", "conduct, work discipline and tidiness need attention"),
   E[:2] + ("ಕೀಳು ಸ್ವಭಾವ, ಧನ ಕೊರತೆ, ಬಂಧುಗಳ ನಡುವೆ ಅವಮಾನ — ಎಚ್ಚರ", "a coarse streak, shortage of means and humiliation among relatives"),
   E[:2] + ("ಆಲಸ್ಯ, ಮಂದ ಬುದ್ಧಿ, ಭಾಗ್ಯ ಮತ್ತು ಧನದ ಕೊರತೆ — ಎಚ್ಚರ", "indolence, a dull mind and a shortage of luck and means"),
   ("ರಾಜರ ಮೂಲಕ ಕೆಲವೊಮ್ಮೆ ಧನ", "occasional wealth through rulers", "ಪರಸ್ಥಳದಲ್ಲಿ ಕೀಳು ಸೇವೆ, ಗಳಿಸಿದ ಧನ ನಷ್ಟ — ಎಚ್ಚರ", "low service away from home and losing what is earned")]),
 (Mo, Ma): (26, [
   ("ಧನವಂತ", "wealthy", "ರಕ್ತ, ಜೀರ್ಣ ಮತ್ತು ಪಿತ್ತ ದೋಷ, ಕಠೋರತೆ — ಎಚ್ಚರ", "blood, digestive and bilious troubles and harshness"),
   E[:2] + ("ದುಃಖ, ಧನ-ಸುಖ ಕೊರತೆ, ಅಂಗದೋಷದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "grief, shortage of means and comfort and a bodily defect"),
   E[:2] + ("ಕೀಳು ನಡತೆ, ಪರರ ಧನದ ಆಸೆ, ಅತಿ ಮಾತು, ಅಸೂಯೆ — ಎಚ್ಚರ", "base conduct, a pull toward others' money, talkativeness and jealousy"),
   ("ಕುದುರೆ-ಆನೆಗಳ ಸೇನೆಯ ಬಲ", "the strength of an army", "")]),
 (Mo, Me): (30, [
   ("ಸುಖ, ಬುದ್ಧಿ, ಬಲ, ಭಾಗ್ಯ, ತೇಜಸ್ಸು, ವಾಕ್ಚತುರ, ಕುಶಲ", "happiness, intelligence, strength, fortune, splendour and skill", ""),
   ("ಬಂಧುಗಳು, ಮಿತ್ರರು, ಸಂತಾನ, ಸುಖ, ಪರಾಕ್ರಮ, ಚಿನ್ನ-ರತ್ನ, ಭಾಗ್ಯ", "relatives, friends, comfort, valour, gold and gems and good fortune", ""),
   ("ಪರಾಕ್ರಮ, ಅರಸನಿಗೆ ಪ್ರಿಯ, ಕೀರ್ತಿ, ಕವಿ, ಮೃದು ಸ್ವಭಾವ", "valour, favour with those in power, fame, poetic gift and a soft nature", ""),
   ("ಗೌರವ, ಧನ, ಕೀರ್ತಿ, ಮಂತ್ರಿ ಸ್ಥಾನ", "honour, wealth, fame and a minister's post", "ಜೀವನದ ಕೊನೆಯ ಭಾಗದಲ್ಲಿ ದುಃಖದ ಪ್ರವೃತ್ತಿ", "some sorrow in the later years")]),
 (Mo, Ju): (34, [
   ("ಅರಸನಂತಹ ಸ್ಥಾನ, ವಿಶಾಲ ಎದೆ, ಅನೇಕ ಮಿತ್ರರು, ಉತ್ತಮ ಶರೀರ, ಬಂಧುಗಳು", "a ruler-like standing, a broad chest, many friends, a fine body and relatives", ""),
   ("ಮಂತ್ರಿ ಅಥವಾ ರಾಜ ಸ್ಥಾನ, ಸುಖ, ಬಂಧುಗಳು, ಸಂಪತ್ತು, ಅನೇಕ ಶಾಸ್ತ್ರಗಳ ಜ್ಞಾನ", "a minister's or ruler's standing, comfort, relatives, wealth and knowledge of many shastras", ""),
   ("ಅತಿ ವಿದ್ಯಾವಂತ, ಕಲೆಗಳಲ್ಲಿ ಪರಿಣತ, ಉತ್ತಮ ವ್ಯಾಪಾರಿ, ಅರಸನಿಗೆ ಪ್ರಿಯ, ಧನವಂತ", "very learned, skilled in the arts, a good trader, favoured by those in power and wealthy", ""),
   ("ವಿದ್ಯೆ, ದಾನಶೀಲತೆ, ಧನ, ಗೌರವ, ಕೀರ್ತಿ, ಮೃದು ಸ್ವಭಾವ, ಉದ್ದ ತೋಳುಗಳು", "learning, charity, wealth, honour, fame and a soft nature", "")]),
 (Mo, Ve): (38, [
   ("ಸ್ತ್ರೀ ಸಹವಾಸದಿಂದ ಸುಖ, ತೇಜಸ್ಸು, ಹಿರಿಯರಿಗೆ ಪ್ರಿಯ, ಮಾಲೆ-ವಸ್ತ್ರ-ಸುಗಂಧ", "comfort through the company of women, splendour, favour with elders, garlands, clothes and scents", ""),
   ("ಸ್ತ್ರೀಯರ ಮೂಲಕ ಸುಖ, ಜಲದಿಂದ ಧನ, ಜನಪ್ರಿಯ, ಅಪಾರ ಭೋಗ", "comfort through women, wealth through water, popularity and many pleasures", ""),
   ("ಬುದ್ಧಿವಂತ, ರಾಜ ವಂಶದ ಕೀರ್ತಿ", "intellect and a lasting name", "ಧನ ಮತ್ತು ಸಂತಾನ ಕಡಿಮೆ, ಅನೇಕ ಸ್ತ್ರೀಯರೊಂದಿಗೆ ಸಂಪರ್ಕ — ಎಚ್ಚರ", "modest means and children and many liaisons"),
   ("ಗೌರವ, ಅಧಿಕಾರ, ಧನ, ರಾಜ ಅಥವಾ ಮಂತ್ರಿ ಸ್ಥಾನ, ಕೀರ್ತಿ, ಅನೇಕ ಜನರ ಸಹಾಯ", "honour, command, wealth, a ruler's or minister's standing, fame and many people around", "")]),
 (Mo, Sa): (42, [
   E[:2] + ("ಸೇವಕ ಸ್ಥಿತಿ, ಕೀಳು ಸ್ವಭಾವ, ಕೋಪ, ಜಿಪುಣತನ, ನಿದ್ರೆ, ಆಲಸ್ಯ — ಎಚ್ಚರ", "servitude, a coarse streak, anger, miserliness, sleepiness and laziness"),
   ("ಜಲ, ಮುತ್ತು, ದೋಣಿಗಳಿಂದ ಧನ, ಗಣಿ ಕೆಲಸ, ಇತರರಿಗೆ ಪ್ರಿಯ", "earnings through water, pearls and boats, work in mines or digging, and being liked", ""),
   ("ಊರಿನಲ್ಲಿ ಶ್ರೇಷ್ಠ, ಅರಸನ ಗೌರವ", "standing among townsmen and honour from the ruler", "ದಾಂಪತ್ಯದಲ್ಲಿ ಸುಖ ಕಡಿಮೆ — ಎಚ್ಚರ", "less ease in the marriage"),
   ("ಕುದುರೆ ಸೇನೆಯಿಂದ ಶತ್ರು ಜಯ, ಕೀರ್ತಿ", "victory over rivals and fame", "")]),
 (Ma, Me): (47, [
   ("ಅಗ್ನಿ ಸಂಬಂಧಿ ಕೆಲಸಗಳಲ್ಲಿ ಕುಶಲ, ಲೋಹ ಕೆಲಸ, ಗುಪ್ತ ಸಂಪತ್ತು", "skill in fire-related work, metalwork and concealed holdings", "ಕ್ರೂರ ಅಥವಾ ತುಂಟ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a harsh or mischievous streak"),
   ("ಮಿತ್ರರು, ಧನ, ಆಹಾರ, ಭೋಗ, ವಾಹನ", "friends, wealth, food, pleasures and conveyances", "ಸ್ವಂತ ಜನರಿಂದ ದೂರ — ಎಚ್ಚರ", "distance from one's own people"),
   ("ವಾದದಲ್ಲಿ ಕುಶಲ", "skill in argument", "ದೇಶದಿಂದ ದೇಶಕ್ಕೆ ಅಲೆದಾಟ, ಕೀಳು ಜನರ ಸೇವೆ — ಎಚ್ಚರ", "aimless travel and serving lowly people"),
   ("ಸೇನಾಧಿಪ, ಪರಾಕ್ರಮ, ಚತುರ, ಅರಸನಿಗೆ ಪ್ರಿಯ", "an army chief's strength, valour, cleverness and favour with those in power", "ಅತಿ ಕ್ರೂರತೆ — ಎಚ್ಚರ", "a very harsh streak")]),
 (Ma, Ju): (51, [
   ("ಮಂತ್ರಿ, ಉತ್ತಮ ಗುಣಗಳು, ದಾನದಲ್ಲಿ ಕೀರ್ತಿ, ಸದಾ ಉತ್ಸಾಹ", "a minister's standing, fine qualities, fame for charity and ever-present zeal", ""),
   ("ಬಂಧುಗಳು, ಮಿತ್ರರು, ಸ್ಥಿರ ಧನ, ಸುಖ, ಅರಸನ ಸೇವೆ, ದೇವ-ಹಿರಿಯರಲ್ಲಿ ಭಕ್ತಿ", "relatives, friends, firm wealth, comfort, service to those in power and devotion", ""),
   ("ಬೆಟ್ಟ, ಕೋಟೆ, ಕಾಡಿನಲ್ಲಿ ಸಂಚಾರ ಪ್ರವೃತ್ತಿ, ಪರಾಕ್ರಮ, ಉತ್ತಮ ಬಂಧುಗಳು", "a liking for travel through hills, forts and forests, valour and good relatives", "ದಾಂಪತ್ಯ ಸುಖ ಕಡಿಮೆ — ಎಚ್ಚರ", "less marital ease"),
   ("ಅರಸನ ಸ್ಥಾನ, ವ್ಯಾಪಕ ಕೀರ್ತಿ, ಧನ, ಪರಿವಾರ, ಕೌಶಲ", "a ruler-like standing, wide fame, wealth, attendants and skill", "")]),
 (Ma, Ve): (55, [
   E[:2] + ("ಕೆಟ್ಟ ಕಾರ್ಯಗಳು, ಸ್ತ್ರೀಯರಿಂದ ಧನ ನಷ್ಟ — ಎಚ್ಚರ", "bad habits and loss of wealth over women"),
   E[:2] + ("ಬಂಧುಗಳು ಮತ್ತು ಮಿತ್ರರ ಕೊರತೆ, ಮಾನಸಿಕ ಒತ್ತಡ — ಎಚ್ಚರ", "fewer relatives and friends and mental pressure"),
   E[:2] + ("ಸ್ತ್ರೀಯರ ಹಿಂದೆ ಅಲೆದಾಟ, ದುಃಖ, ಕೀಳು ನಡತೆ — ಎಚ್ಚರ", "chasing women, grief and poor conduct"),
   ("ಅಸ್ತ್ರ ವಿದ್ಯೆಯಲ್ಲಿ ಪರಿಣತ, ಬುದ್ಧಿ, ವಿದ್ಯೆ, ಧನ, ವಸ್ತ್ರ-ಹೂವು, ಕೀರ್ತಿ, ಮಂತ್ರಿ", "skill in weapons, intelligence, learning, wealth, fine things, fame and a minister's post", "")]),
 (Ma, Sa): (59, [
   ("ಯುದ್ಧದಲ್ಲಿ ಜಯ", "success in contest", "ತಾಯಿಯೊಂದಿಗೆ ಮನಸ್ತಾಪ ಮತ್ತು ಭಾಗ್ಯ ಕುಂದುವ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "friction with the mother and a declining fortune"),
   E[:2] + ("ಆಹಾರ ಮತ್ತು ಸುಖದ ಕೊರತೆ, ಸ್ವಂತ ಜನರಿಂದ ದೂರ, ಮಿತ್ರರ ಕೊರತೆ — ಎಚ್ಚರ", "shortage of food and comfort, distance from own people and few friends"),
   E[:2] + ("ದಾಂಪತ್ಯ ಸುಖ ಕೊರತೆ, ಬಡತನ, ಆರೋಗ್ಯ ತೊಂದರೆ, ದೋಷಗಳು — ಎಚ್ಚರ", "less marital ease, poverty, poor health and vices"),
   ("ರಾಜರ ಮೂಲಕ ಧನ", "wealth through those in power", "ಬಹು ದೊಡ್ಡ ತಪ್ಪಿಗೆ ದಂಡನೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to penalty for a serious lapse")]),
 (Me, Ju): (63, [
   ("ಸುಂದರ ರೂಪ, ಉತ್ತಮ ಗುಣ, ವಿದ್ಯೆ, ಅರಸನ ಗೌರವ, ಇಂದ್ರಿಯ ಜಯ, ವಾಹನ-ಸುಖ", "a pleasing look, fine qualities, learning, honour from rulers, self-control, conveyances and comfort", ""),
   ("ಬಂಧುಗಳು, ಮಿತ್ರರು, ಸುಖ, ಭಾಗ್ಯ, ಧನ, ರಾಜ ಕೃಪೆ, ಕೌಶಲ", "relatives, friends, comfort, fortune, wealth, favour of rulers and skill", ""),
   ("ಸದ್ಗುಣಿ ಪತ್ನಿ, ಶತ್ರು ಜಯ, ಅನೇಕ ಮಿತ್ರರು, ಧನ, ಪರಾಕ್ರಮ, ತಂದೆಯಿಂದ ಕೀರ್ತಿ", "a virtuous spouse, victory over rivals, many friends, wealth, valour and fame through the father", ""),
   ("ಮಂತ್ರಿ, ಗೌರವ, ಅಧಿಕಾರ, ಕೀರ್ತಿ, ವಿನಯ", "a minister's standing, honour, command, fame and modesty", "")]),
 (Me, Ve): (67, [
   ("ಉತ್ತಮ ಶರೀರ, ವಿದ್ಯೆ, ಸದಾ ಭಾಗ್ಯ, ಅರಸನ ಗೌರವ, ಧನ, ಬ್ರಾಹ್ಮಣ-ದೇವ ಭಕ್ತಿ, ಕೀರ್ತಿ", "a fine physique, learning, steady fortune, honour from rulers, wealth, devotion and fame", ""),
   ("ಮಿತ್ರರು, ಬಂಧುಗಳು, ಭಾಗ್ಯ, ಮಂತ್ರಿ ಅಥವಾ ರಾಜ ಸ್ಥಾನ, ಸುಖ", "friends, relatives, fortune, a minister's or ruler's standing and comfort", ""),
   ("ಅನೇಕ ಉತ್ತಮ ಸ್ತ್ರೀಯರ ಸಹವಾಸ, ಭೋಗ, ಧನ, ಅಧಿಕಾರ, ಅರಸನಿಗೆ ಪ್ರಿಯ", "the company of many good women, pleasures, money, authority and favour with rulers", ""),
   ("ನೀತಿ ಶಾಸ್ತ್ರ ಜ್ಞಾನ, ಅರಸನ ಸ್ಥಾನ, ಸದ್ಗುಣಿ, ಕೀಳರಿಗೆ ಆಶ್ರಯ ನೀಡದವನು, ಧನ, ಕೆಲಸಗಳಲ್ಲಿ ಉತ್ತಮ ಆರಂಭ, ಕುಶಲ", "knowledge of policy, a ruler-like standing, virtue, wealth, a good start to undertakings and skill", "")]),
 (Me, Sa): (71, [
   E[:2] + ("ಅಶುಚಿತ್ವ, ವಿದ್ಯೆ-ಧನ-ವಾಹನ ಕೊರತೆ, ಭಾಗ್ಯ ಕುಂದುವ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "uncleanliness, little learning, wealth or vehicles, and a declining fortune"),
   E[:2] + ("ಆಹಾರ-ಪಾನೀಯ, ಬಂಧುಗಳ ಕೊರತೆ, ಮಿತ್ರರ ಕೊರತೆ, ಮೂರ್ಖತನ — ಎಚ್ಚರ", "shortage of food and drink, few relatives and friends and foolishness"),
   E[:2] + ("ಶ್ರೀಮಂತನ ಸೇವಕ ಸ್ಥಿತಿ, ಇತರರಿಗೆ ಹಾನಿ ಮಾಡುವ ಪ್ರವೃತ್ತಿ, ಅಶುಚಿತ್ವ, ಸತ್ಯದಲ್ಲಿ ಕೊರತೆ — ಎಚ್ಚರ", "service to a rich person, a lean to harm others, uncleanliness and lapses in truth"),
   ("ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಬಂಧುಗಳು, ಮಿತ್ರರು, ವಾಹನ, ಧನ", "victory over rivals, relatives, friends, conveyances and wealth", "")]),
 (Ju, Ve): (75, [
   ("ಗುರುವಿನ ಉಪದೇಶದಿಂದ ಅರಸನಂತಹ ಸ್ಥಾನ (ಬ್ರಾಹ್ಮಣನಾದರೂ)", "through a teacher's guidance, a ruler-like standing", ""),
   ("ಶತ್ರು ಜಯ, ಬಂಧುಗಳು, ಮಿತ್ರರು, ವಾಹನ, ಧನ, ದೇವ-ಬ್ರಾಹ್ಮಣ ಗೌರವ", "victory over rivals, relatives, friends, conveyances, wealth and respect for the divine and the learned", ""),
   ("ಸದ್ಗುಣಿ ಪತ್ನಿ, ರತ್ನ, ಐಶ್ವರ್ಯ, ಸುಖ, ಉತ್ತಮ ವಾಹನ, ಭೋಗ", "a virtuous spouse, gems, riches, happiness, good conveyances and pleasures", ""),
   ("ವ್ಯಾಪಕ ಅಧಿಕಾರ ಮತ್ತು ಗೌರವ, ಧನ, ಅರಸನ ಸ್ಥಾನ, ಅನೇಕ ಸೇವಕರು", "wide command and honour, riches, a ruler-like standing and many servants", "")]),
 (Ju, Sa): (79, [
   ("ಉತ್ತಮ ವಂಶ, ವಿದ್ಯಾವಂತ, ಧನವಂತ", "a noble family, learning and wealth", "ಕಾಮ ಮತ್ತು ಕಠಿಣ ಸ್ವಭಾವ, ಸುಖ ಸೀಮಿತ, ದುಷ್ಟತನದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "passion, a hard streak, limited comfort and a lean to harshness"),
   ("ಮಂತ್ರಿ, ರೋಗರಹಿತ, ಯಶಸ್ಸು, ಬಂಧುಗಳು, ಮಿತ್ರರು, ಪ್ರೀತಿ, ಸುಖ", "a minister's standing, freedom from disease, success, relatives, friends, affection and comfort", ""),
   ("ಧೈರ್ಯ", "courage", "ಸ್ತ್ರೀಯರೊಂದಿಗೆ ವೈರದಿಂದ ಧನ ನಷ್ಟ, ದೋಷಗಳು, ವಂಚನೆ, ಪಿತ್ರಾರ್ಜಿತದ ಆಸೆ — ಎಚ್ಚರ", "loss of wealth through quarrels with women, vices, craftiness and greed for inheritance"),
   ("ಅರಸನಿಗೆ ಪ್ರಿಯ, ರಾಜ ಸ್ಥಾನ, ಸ್ಥಿರತೆ", "favour with rulers, a ruler-like standing and steadiness", "ಸಂತಾನ ಸೀಮಿತ — ಎಚ್ಚರ", "limited progeny")]),
 (Ve, Sa): (83, [
   ("ಅನೇಕ ಸ್ತ್ರೀಯರ ಸಹವಾಸ, ತೇಜಸ್ವಿ ಶರೀರ, ಸುಖ, ಭೋಗ, ಧನ, ಅನೇಕ ಸೇವಕರು", "the company of many women, a splendid body, comfort, pleasures, wealth and many servants", ""),
   ("ಮಿತ್ರರ ಮೂಲಕ ಧನ, ಬಂಧುಗಳ ಗೌರವ, ಅರಸನ ಸಾಮೀಪ್ಯ", "gains through friends, honour among relatives and nearness to those in power", ""),
   ("ಸ್ತ್ರೀಯರು, ರತ್ನ, ಧನ, ಕೀರ್ತಿ, ಭೋಗ", "women, gems, wealth, fame and pleasures", ""),
   ("ದ್ವಂದ್ವರಹಿತ, ಉತ್ತಮ ಕಾರ್ಯಗಳು, ಪ್ರಸಿದ್ಧ ಮಂತ್ರಿ", "freedom from extremes, fine deeds and a renowned minister's post", "")]),
}
P = {k: (v[0], [tuple(e) + ("",) * (4 - len(e)) for e in v[1]]) for k, v in P.items()}
HN = {1: ("ಲಗ್ನ", "Lagna"), 4: ("೪ನೇ ಭಾವ", "4th"), 7: ("೭ನೇ ಭಾವ", "7th"), 10: ("೧೦ನೇ ಭಾವ", "10th")}


def compute(lons, lagna, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    out = []
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)
    hs = ch.house
    for (a, b), (sl0, rows) in P.items():
        h = hs[a]
        if hs[b] != h or h not in HN:
            continue
        gk, ge, ck, ce = rows[(1, 4, 7, 10).index(h)]
        sl = f"{sl0}-{sl0 + 3}"
        ttl = f"{pn(a)} + {pn(b)} — {HN[h][i]}" if i == 0 else f"{a} + {b} in the {HN[h][i]}"
        src = f"{SRC[i]}, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}"
        g, c = (gk, ge)[i], (ck, ce)[i]
        if g:
            out.append({"kind": "raja", "key": f"sv31_{a}{b}_{h}", "title": ttl, "text": g, "source": src})
        if c:
            out.append({"kind": "care", "key": f"sv31_{a}{b}_{h}c", "title": ttl, "text": c, "source": src})
    return out
