"""Saravali (Kalyana Varma; R. Santhanam's translation, Vol. 2), ch. 33 "Tenth house".
sl.8-13 one planet, sl.14-48 two, three and four planets in the 10th from the Moon (the 10th sign from the Moon,
counting the planets other than the Moon in it); sl.62 malefics there aspected by benefics; sl.65-80 the sign of the 10th
from the stronger of the Lagna and the Moon; sl.81 the relative through whom gain comes; sl.82 gains when the Lagna,
the 2nd and the 11th hold strong planets.  Texts are re-worded as tendencies; the book's lines on prison, disease and
loss are turned into areas needing care.  Planets are matched exactly: the group in that sign must be the group named."""
import yogas as Y
from dashaphala import KN as PKN, LORD
import names

SRC = ("ಸಾರಾವಳಿ ಅಧ್ಯಾಯ ೩೩", "Saravali Ch. 33")
SEVEN = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
BEN = ("Mercury", "Jupiter", "Venus")
S, Ma, Me, Ju, Ve, Sa = "Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"
# (planets, sloka, good_kn, good_en, care_kn, care_en)
ONE = {
 S: (8, "ಕಾರ್ಯಗಳಲ್ಲಿ ಯಶಸ್ಸು, ಧನ, ಬಲ, ಅಧಿಕಾರ, ಇತರರಿಗೆ ಆಶ್ರಯ ನೀಡುವ ಗುಣ", "success in undertakings, wealth, strength, authority and a patronising nature", "", ""),
 Ma: (9, "ಪರಾಕ್ರಮದ ಕಾರ್ಯಗಳಲ್ಲಿ ಆಸಕ್ತಿ, ಪರಸ್ಥಳದಲ್ಲಿ ವಾಸ", "an interest in bold deeds and life in a foreign place", "ಭೋಗ ಲಾಲಸೆ ಮತ್ತು ಕ್ರೂರ ನಡತೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a pull toward indulgence and a harsh streak"),
 Me: (10, "ವಿದ್ಯಾವಂತ, ಧನವಂತ, ವೇದ ಜ್ಞಾನ, ಕಲಾ ಪರಿಣತಿ, ಅಧಿಕಾರಿಗಳ ಮೆಚ್ಚುಗೆ, ಕೀರ್ತಿ", "learning, wealth, knowledge of sacred texts, skill in the arts, favour of those in power and fame", "", ""),
 Ju: (11, "ಆಸೆಗಳ ಈಡೇರಿಕೆ, ಧರ್ಮನಿಷ್ಠೆ, ಸಮೃದ್ಧಿ, ಸಲಹೆಗಾರನ ಸ್ಥಾನ, ಕೀರ್ತಿ", "wishes fulfilled, righteousness, prosperity, the post of an adviser and fame", "", ""),
 Ve: (12, "ಸೌಭಾಗ್ಯ, ಸೌಂದರ್ಯ, ಕೀರ್ತಿ, ಕಾರ್ಯ ಸಿದ್ಧಿ, ಧನ, ಅಧಿಕಾರಿಗಳ ಗೌರವ", "good fortune, beauty, fame, success in undertakings, wealth and honour from those in power", "", ""),
 Sa: (13, "", "", "ಆರೋಗ್ಯ ಮತ್ತು ಹಣಕಾಸಿನಲ್ಲಿ ಕಷ್ಟ, ಸಂತಾನ ವಿಷಯದಲ್ಲಿ ಚಿಂತೆ — ಎಚ್ಚರ", "hardship in health and means, and worry over children"),
}
TWO = {
 (S, Ma): (14, "ಜ್ಯೋತಿಷ್ಯ ಮತ್ತು ತರ್ಕದಲ್ಲಿ ಪರಿಣತಿ, ಶ್ರಮಜೀವಿ", "skill in astrology and logic; a hard worker", "ಕೆಮ್ಮು ಮತ್ತು ಎದೆಯ ತೊಂದರೆ — ಎಚ್ಚರ", "chest and cough troubles"),
 (S, Me): (15, "ವಸ್ತ್ರ ಮತ್ತು ಆಭರಣ, ವ್ಯಾಪಾರ, ಜಲ ಸಂಬಂಧಿ ಜೀವನೋಪಾಯ", "clothes and ornaments, trade and a living linked to water", "", ""),
 (S, Ju): (16, "ಕಾರ್ಯ ಸಿದ್ಧಿ, ಅಧಿಕಾರಿಗಳ ಗೌರವ, ಧೈರ್ಯ, ಕೀರ್ತಿ", "success in undertakings, honour from those in power, courage and fame", "", ""),
 (S, Ve): (17, "ಇತರರಿಗೆ ಆಶ್ರಯ, ಸೌಭಾಗ್ಯ, ಅಧಿಕಾರಿಗಳ ಪ್ರೀತಿ, ಪತ್ನಿಯ ಸಹಾಯದಿಂದ ಸಂಪತ್ತು ವೃದ್ಧಿ", "patronage of others, good fortune, favour of those in power and gains through the spouse", "", ""),
 (S, Sa): (18, "", "", "ನಿರ್ಬಂಧ, ಸೇವಾ ವೃತ್ತಿ, ಧನ ಕೊರತೆ, ಕಳ್ಳತನದಿಂದ ನಷ್ಟ — ಎಚ್ಚರ", "restraint, a service role, shortage of means and loss through theft"),
 (Ma, Me): (19, "ಬಿಲ್ಲುವಿದ್ಯೆಯಲ್ಲಿ ಕುಶಲ, ಅತಿ ಪರಾಕ್ರಮ", "skill in archery and great valour", "ಶತ್ರುಗಳು ಹೆಚ್ಚುವ ಪ್ರವೃತ್ತಿ", "a lean toward many rivals"),
 (Ma, Ju): (20, "ಪ್ರಬಲ ನಾಯಕತ್ವ, ಮಿತ್ರರ ಮೂಲಕ ಧನ, ಸೌಭಾಗ್ಯ", "strong leadership, gain through friends and good fortune", "", ""),
 (Ma, Ve): (21, "ಪರಸ್ಥಳ ವಾಸ, ಚಿನ್ನ ಮತ್ತು ರತ್ನಗಳ ವ್ಯಾಪಾರ, ಸ್ತ್ರೀಯರ ಮೂಲಕ ಪ್ರಗತಿ", "life away from home, trade in gold and gems and progress through women", "", ""),
 (Ma, Sa): (22, "ಸಾಹಸ ಪ್ರವೃತ್ತಿ", "a venturesome nature", "ಕೀಳು ನಡತೆ ಮತ್ತು ರೋಗದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to low conduct and ill health"),
 (Ju, Me): (23, "ಧನವಂತ, ಅಧಿಕಾರಿಗಳ ಗೌರವ, ಧರ್ಮನಿಷ್ಠೆ, ಜನನಾಯಕ, ಕೀರ್ತಿ", "wealth, honour from those in power, righteousness, leadership of people and fame", "", ""),
 (Me, Ve): (24, "ಮಿತ್ರರು, ವಿದ್ಯೆ, ಪತ್ನಿ, ಧನ ಮತ್ತು ಸುಖ; ಮಂತ್ರಿ ಅಥವಾ ಪ್ರಾಂತ ಮುಖ್ಯಸ್ಥನ ಸ್ಥಾನ", "friends, learning, a spouse, wealth and happiness; the post of a minister or provincial head", "", ""),
 (Me, Sa): (25, "ಗ್ರಂಥ ರಚನೆ, ಬೋಧನೆ, ಕೀರ್ತಿ; ಕುಂಬಾರಿಕೆಯಂತಹ ಕರಕುಶಲ", "authorship, teaching, fame and craft work such as pottery", "", ""),
 (Ju, Ve): (26, "ಉನ್ನತ ಅಧಿಕಾರಿಯ ಸೇವೆ, ಬ್ರಾಹ್ಮಣರ ನಾಯಕತ್ವ, ವಿದ್ಯಾದಾನ, ಕುಶಲತೆ, ದುಃಖರಹಿತ", "service to a high authority, leadership of the learned, teaching, skill and freedom from grief", "", ""),
 (Sa, Ju): (27, "ಸ್ಥಿರ ವಾಸಸ್ಥಾನ", "a settled residence", "ಇತರರಿಗೆ ನೋವು ನೀಡುವ ಮತ್ತು ವಯಸ್ಸಿಗಿಂತ ಹೆಚ್ಚು ಗಂಭೀರ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to hurt others and a heaviness beyond one's years"),
 (Ve, Sa): (28, "ಕಲಾವಿದ, ಸುಗಂಧ ದ್ರವ್ಯದ ವ್ಯಾಪಾರ, ವೈದ್ಯ ವೃತ್ತಿ", "an artist, a trader in scents, or a physician", "", ""),
}
THREE = {
 (S, Ma, Me): ("ಭಾಗ್ಯವಂತ, ಜನರಲ್ಲಿ ಶ್ರೇಷ್ಠ, ಅರಸನಿಗೆ ಸಮಾನ ಸ್ಥಾನ, ಎಲ್ಲರ ಗೌರವ", "fortunate, outstanding among people, a standing like a ruler's and honour from all", "", ""),
 (S, Ma, Ju): ("ಭಾಗ್ಯವಂತ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಸಮೃದ್ಧಿ", "fortunate, victory over rivals and abundance", "", ""),
 (S, Ma, Ve): ("ಸಾಹಸ ಮತ್ತು ಕುಶಲತೆ", "daring and skill", "ಕ್ರೂರತೆ ಮತ್ತು ಇತರರ ಧನದ ಮೇಲೆ ಆಸೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a harsh streak and a pull toward others' wealth"),
 (S, Ma, Sa): ("", "", "ಕ್ರೂರ ಕಾರ್ಯ, ವಿವೇಚನೆಯ ಕೊರತೆ ಮತ್ತು ನಡತೆಯ ದೋಷಗಳ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to harsh acts, poor judgement and flawed conduct"),
 (S, Me, Ju): ("ವಿದ್ಯಾವಂತ, ಸುಂದರ, ಧರ್ಮನಿಷ್ಠ, ಬಂಧುಗಳಿಗೆ ಪ್ರಿಯ", "learned, handsome, righteous and dear to relatives", "", ""),
 (S, Me, Ve): ("ಕೀರ್ತಿ, ಧರ್ಮನಿಷ್ಠೆ, ಕೋಪರಹಿತ, ಅಜೇಯ, ಭಾಗ್ಯ ಮತ್ತು ವಸ್ತ್ರ ಸಮೃದ್ಧಿ", "fame, righteousness, freedom from anger, an unbeaten nature, good fortune and plenty of clothing", "", ""),
 (S, Me, Sa): ("", "", "ಕ್ರೌರ್ಯ, ಚಂಚಲ ಮನಸ್ಸು, ಧರ್ಮದಲ್ಲಿ ಆಸಕ್ತಿ ಕೊರತೆ, ಆಯುಧ ಮತ್ತು ಅಗ್ನಿಯಿಂದ ಅಪಾಯ — ಎಚ್ಚರ", "harshness, a fickle mind, little interest in dharma and risk from weapons and fire"),
 (S, Ju, Ve): ("ಭಾಗ್ಯವಂತ, ವಿದ್ಯೆಯಿಂದ ಗಳಿಕೆ, ಧರ್ಮನಿಷ್ಠೆ, ಸದಾ ಸುಖ ಭೋಗ", "fortunate, earning by learning, righteous and ever enjoying comforts", "", ""),
 (S, Ju, Sa): ("ಗೌರವ ಮತ್ತು ಪರಾಕ್ರಮ", "honour and valour", "ಪ್ರಸಿದ್ಧ ವಂಶದ ಹಿನ್ನೆಲೆಯಿಲ್ಲದಿರುವುದು", "no notable family background to lean on"),
 (S, Ve, Sa): ("", "", "ಜಿಪುಣತನ, ಚಂಚಲತೆ ಮತ್ತು ಇತರರ ತಿರಸ್ಕಾರ — ಎಚ್ಚರ", "stinginess, fickleness and being shunned by others"),
 (Ma, Me, Ju): ("ಧರ್ಮನಿಷ್ಠ, ದೊಡ್ಡ ಕುಟುಂಬ ಮತ್ತು ಸಂತಾನ, ವಿದ್ಯಾವಂತ, ಧನವಂತ", "righteous, a large family and children, learning and wealth", "", ""),
 (Ma, Me, Ve): ("ಕಲೆಗಳಲ್ಲಿ ಆಸಕ್ತಿ, ಹೂಮಾಲೆ ಅಥವಾ ಚಿನ್ನದ ಕೆಲಸ, ಎಲ್ಲರಿಗೆ ಪ್ರಿಯ", "an interest in the arts, work with garlands or gold and being dear to all", "", ""),
 (Ma, Me, Sa): ("ಧರ್ಮ ಬುದ್ಧಿ", "a sense of dharma", "ನಿದ್ರೆಯ ಆಸಕ್ತಿ ಮತ್ತು ಕೆಟ್ಟ ನಡತೆಯ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to oversleeping and poor conduct"),
 (Ma, Ju, Ve): ("ಧನವಂತ, ಪರಾಕ್ರಮಿ, ದೇವರು ಮತ್ತು ಬ್ರಾಹ್ಮಣರ ಪೂಜೆಯಲ್ಲಿ ಆಸಕ್ತಿ", "wealthy, valorous and devoted to honouring gods and the learned", "", ""),
 (Ma, Ju, Sa): ("", "", "ವಿದ್ಯೆ, ಧನ ಮತ್ತು ಆಪ್ತರ ಕೊರತೆ; ಸುಖ ಕಡಿಮೆ — ಎಚ್ಚರ", "a shortage of learning, means and close ones; little ease"),
 (Ma, Ve, Sa): ("ಮಂತ್ರಿ ಅಥವಾ ಶ್ರೇಷ್ಠ ಸ್ಥಾನ, ಧನವಂತ, ಅನೇಕ ವೃತ್ತಿಗಳು, ಇತರ ಮತಗಳಲ್ಲಿ ಆಸಕ್ತಿ", "a minister's or other eminent post, wealth, many professions and an interest in other faiths", "", ""),
 (Me, Ju, Ve): ("ಎಲ್ಲ ಆಸೆಗಳ ಈಡೇರಿಕೆ (ವೃಷಭ ಅಥವಾ ತುಲಾದಲ್ಲಿ ಇದ್ದರೆ)", "all wishes fulfilled when this falls in Vrishabha or Tula", "ಬೇರೆ ರಾಶಿಯಲ್ಲಿ ಆರೋಗ್ಯದ ತೊಂದರೆ ಸಾಧ್ಯ", "in other signs, a chance of ill health"),
 (Me, Ju, Sa): ("ಗ್ರಂಥ ರಚನೆ, ಧನವಂತ, ವಿನಯ, ಸಂಚಾರ ಪ್ರವೃತ್ತಿ, ಸುಂದರ", "authorship, wealth, modesty, a liking for travel and good looks", "", ""),
 (Me, Ve, Sa): ("ಜ್ಞಾನ, ಪರಸ್ಥಳದಲ್ಲಿ ವಾಸ, ಶ್ರಮಶೀಲ, ಸಂಯಮ", "wisdom, life abroad, diligence and restraint", "", ""),
 (Ju, Ve, Sa): ("ವಿದ್ಯಾವಂತ, ಧರ್ಮನಿಷ್ಠ, ದಯಾಳು", "learned, righteous and kind", "", ""),
}
FOUR = {
 (S, Ma, Me, Ju): ("ಪರಾಕ್ರಮಿ, ದಾನಶೀಲ, ಎಲ್ಲ ಕಾರ್ಯಗಳಲ್ಲಿ ಆಸಕ್ತಿ", "valorous, charitable and keen in every kind of deed", "ಗಾಯದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to injury"),
 (S, Ma, Me, Ve): ("ಹೂಮಾಲೆ ವ್ಯಾಪಾರ, ಬರವಣಿಗೆ ಅಥವಾ ಕಲಾ ವೃತ್ತಿ", "dealing in garlands, writing or the arts", "", ""),
 (S, Ma, Me, Sa): ("ಧನ, ವಾಹನ ಮತ್ತು ವೈಭವ", "wealth, conveyances and grandeur", "", ""),
 (S, Me, Ju, Ve): ("ಸಾಮಾನ್ಯ ವೃತ್ತಿಯಲ್ಲಿದ್ದರೂ ಶ್ರೇಷ್ಠತೆ, ಸಂತಾನ ಮತ್ತು ಕೃಷಿಯಿಂದ ಜೀವನ", "excellence even in a modest trade, children and a living from the land", "", ""),
 (S, Me, Ju, Sa): ("ಭಾಗ್ಯ, ವಾಕ್ಚಾತುರ್ಯ, ಕೃಷಿಯಲ್ಲಿ ಆಸಕ್ತಿ", "good fortune, eloquence and an interest in agriculture", "ಕಠಿಣ ಮನಸ್ಸಿನ ಪ್ರವೃತ್ತಿ", "a hard-hearted streak"),
 (Ma, Me, Ju, Ve): ("ಕುಶಲ, ಧೈರ್ಯಶಾಲಿ, ಯುದ್ಧದಲ್ಲಿ ಅಜೇಯ", "skilful, courageous and unbeaten in contest", "", ""),
 (Ma, Me, Ju, Sa): ("ಶತ್ರುಗಳನ್ನು ಗೆಲ್ಲುವ ಶಕ್ತಿ", "the power to overcome rivals", "ಸ್ವಚ್ಛತೆಯ ಕೊರತೆ ಮತ್ತು ಜಗಳದ ಪ್ರವೃತ್ತಿ — ಎಚ್ಚರ", "a lean to untidiness and a love of conflict"),
 (Ma, Me, Ve, Sa): ("ಅಪಾರ ವಿದ್ಯೆ, ಪರಾಕ್ರಮ ಮತ್ತು ವಿಶಾಲ ಶರೀರ", "abundant learning, valour and a broad frame", "", ""),
 (Ma, Ju, Ve, Sa): ("ಧೈರ್ಯ, ಕುಟುಂಬ ಮತ್ತು ಧನ", "courage, family and wealth", "", ""),
 (Me, Ju, Ve, Sa): ("ಶಾಂತ ಸ್ವಭಾವ, ಬುದ್ಧಿವಂತ, ಜನಪ್ರಿಯ", "a calm nature, intelligence and popularity", "", ""),
}
SIGNS = [
 ("ತೋಟ, ಬುದ್ಧಿ ಕೆಲಸ, ಸೇವೆ, ಕೃಷಿ, ರಸ ವ್ಯಾಪಾರ ಅಥವಾ ದೂತ ಕೆಲಸ", "gardens, intellectual work, service, agriculture, trade in juices, or work as an envoy"),
 ("ಬಂಡಿ, ಜಾನುವಾರು, ಪಕ್ಷಿ, ಅರಣ್ಯ ಪ್ರಾಣಿ ಅಥವಾ ಧಾನ್ಯ ಸಂಗ್ರಹ", "carts, cattle, birds, forest animals or gathering grain"),
 ("ಜಲ ವ್ಯಾಪಾರ, ರತ್ನ, ಪಾತ್ರೆ, ಶಂಖ, ಬರವಣಿಗೆ ಮತ್ತು ಲೆಕ್ಕಪತ್ರ", "trade in water goods, gems, vessels and conches; writing and accounts"),
 ("ಆಯುಧ, ಚಿನ್ನದ ಆಭರಣ, ಬಾಣ ಮತ್ತು ಬೇಟೆ", "weapons, gold ornaments, arrows and hunting"),
 ("ರತ್ನ, ಚಿನ್ನ, ಕಲ್ಲು, ಕೃಷಿ, ಹಸು ಮತ್ತು ಧಾನ್ಯ", "gems, gold, stone, agriculture, cows and grain"),
 ("ವಾಹನ, ರತ್ನ, ಚಿನ್ನ, ಸುಗಂಧ, ಸಂಗೀತ, ಕಲೆ ಮತ್ತು ಬರವಣಿಗೆ", "vehicles, gems, gold, scents, music, the arts and writing"),
 ("ಬೋಧನೆ, ಚಿನ್ನದ ವ್ಯಾಪಾರ, ಮಿತ್ರರು, ಹಸು-ಎಮ್ಮೆ, ಜಲೋತ್ಪನ್ನ, ಧಾನ್ಯ, ಹಣ್ಣು, ಕೃಷಿ ಮತ್ತು ಕಲೆ", "teaching, trade in gold, friends, cattle, water products, grain, fruit, agriculture and the arts"),
 ("ಸ್ತ್ರೀ ಸಂಪರ್ಕ, ಕೃಷಿ, ರಾಜಸೇವೆ, ವೈದ್ಯಕೀಯ, ಕಬ್ಬಿಣದ ಕೆಲಸ ಮತ್ತು ಧಾನ್ಯ", "dealings with women, agriculture, royal service, medical work, ironwork and grain"),
 ("ಅರಸನ ಅಡಿಯಲ್ಲಿ ಮಂತ್ರಿ ಪದ, ಕೋಟೆ ರಕ್ಷಣೆ, ಪಶುಗಳು, ಕುದುರೆ, ಉರುವಲು, ಶಕುನ ಮತ್ತು ಗಣಿತ, ವೈದ್ಯ", "a minister's post, guarding forts, cattle, horses, firewood, omens, mathematics and medicine"),
 ("ತೋಟಗಾರಿಕೆ, ರಾಸಾಯನಿಕ ಮತ್ತು ಜಲೋತ್ಪನ್ನ ವಸ್ತುಗಳು", "gardening, chemicals and water products"),
 ("ಆಯುಧ, ಅಗ್ನಿ ಸಂಬಂಧಿ ಕೆಲಸ, ಭಾರ ಹೊರುವ ಶ್ರಮ", "weapons, fire-related work and carrying loads"),
 ("ಆಯುಧ, ಜಲೋತ್ಪನ್ನ ವಸ್ತುಗಳ ಮಾರಾಟ", "weapons and the sale of water products"),
]
REL = {S: ("ತಂದೆಯ ಮೂಲಕ", "through the father"), Ma: ("ಪ್ರತಿಸ್ಪರ್ಧಿಗಳ ಮೂಲಕ", "through rivals"), Me: ("ಮಿತ್ರರ ಮೂಲಕ", "through friends"),
       Ju: ("ಸಹೋದರರ ಮೂಲಕ", "through brothers"), Ve: ("ಸ್ತ್ರೀಯರ ಮೂಲಕ", "through women"), Sa: ("ಸೇವಕರ ಮೂಲಕ", "through servants"), "Moon": ("ತಾಯಿಯ ಮೂಲಕ", "through the mother")}


def compute(lons, lagna, shad_rows, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    sg, hs = ch.sign, ch.house
    ratio = {r["planet"]: r["ratio"] for r in shad_rows}
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)
    out = []
    src = lambda sl: f"{SRC[i]}, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}"

    def add(key, title, good, care, sl):
        if good:
            out.append({"kind": "raja", "key": key, "title": title, "text": good, "source": src(sl)})
        if care:
            out.append({"kind": "care", "key": key + "c", "title": title, "text": care, "source": src(sl)})
    # planets in the 10th sign from the Moon, excluding the Moon
    t10 = (sg["Moon"] + 9) % 12
    group = [p for p in SEVEN if p != "Moon" and sg[p] == t10]
    nm = ", ".join(pn(p) for p in group)
    pre = ("ಚಂದ್ರನಿಂದ ೧೦ನೇ ಭಾವದಲ್ಲಿ " if i == 0 else "In the 10th from the Moon: ")
    ordr = {p: k for k, p in enumerate(SEVEN)}
    if group:
        tbl = {1: ONE, 2: TWO, 3: THREE, 4: FOUR}.get(len(group))
        key = tuple(sorted(group, key=lambda p: ordr[p])) if len(group) > 1 else group[0]
        e = None
        if tbl is not None:
            if len(group) == 1:
                e = tbl.get(group[0])
            else:
                for k, v in tbl.items():
                    if set(k) == set(group):
                        e = v
                        break
        if e is not None:
            if len(group) == 1:
                sl, gk, ge, ck, ce = e
            elif len(group) == 2:
                sl, gk, ge, ck, ce = e
            else:
                gk, ge, ck, ce = e
                sl = {3: "23-48", 4: "49-60"}[len(group)]
            add("sv33_grp", pre + nm, (gk, ge)[i], (ck, ce)[i], sl)
        # malefics aspected by benefics (sl.62)
        mal = [p for p in group if p in (S, Ma, Sa)]
        if mal and any(ch.aspects_house(b, hs[mal[0]]) for b in BEN if b not in group):
            out.append({"kind": "raja", "key": "sv33_62", "title": pre + nm,
                        "text": ("ವೈದ್ಯ, ಪುರೋಹಿತ ಅಥವಾ ಜ್ಯೋತಿಷ್ಯ ವೃತ್ತಿಯ ಕಡೆಗೆ ಒಲವು" if i == 0 else "a lean toward medicine, priestly work or astrology"),
                        "source": src("62")})
    # livelihood by the 10th sign from the stronger of Lagna and Moon (sl.65-80)
    lr = ratio.get("Moon", 0) >= ratio.get(ch.lord(1), 0)
    base = sg["Moon"] if lr else lagna
    t = (base + 9) % 12
    who = ("ಚಂದ್ರನಿಂದ" if lr else "ಲಗ್ನದಿಂದ") if i == 0 else ("from the Moon" if lr else "from the Lagna")
    out.append({"kind": "raja", "key": "sv33_sign", "title": (f"ಜೀವನೋಪಾಯ: ೧೦ನೇ ರಾಶಿ {names.RASI_KN[t]} ({who})" if i == 0 else f"Livelihood: 10th sign {names.RASI_EN[t]} ({who})"),
                "text": SIGNS[t][i], "source": src("66-80")})
    # sl.81 relative through whom gain comes: planets in the 10th house from the Lagna
    for p in SEVEN:
        if hs[p] == 10:
            out.append({"kind": "raja", "key": f"sv33_81_{p}", "title": (f"{PKN[p]} ೧೦ನೇ ಭಾವದಲ್ಲಿ" if i == 0 else f"{p} in the 10th"),
                        "text": ("ಲಾಭ " if i == 0 else "gains ") + REL[p][i] + (" (ಗ್ರಹ ಬಲವಾಗಿದ್ದರೆ)" if i == 0 else " (if the planet is strong)"),
                        "source": src("81")})
    # sl.82
    if all(any(ratio.get(p, 0) >= 1 for p in ch.occ(h)) for h in (1, 2, 11)):
        out.append({"kind": "raja", "key": "sv33_82", "title": ("ಲಗ್ನ, ೨ ಮತ್ತು ೧೧ನೇ ಭಾವಗಳಲ್ಲಿ ಬಲವಾದ ಗ್ರಹಗಳು" if i == 0 else "Strong planets in the Lagna, 2nd and 11th"),
                    "text": ("ಅನೇಕ ದಾರಿಗಳಲ್ಲಿ ಲಾಭ ಬರುವ ಪ್ರವೃತ್ತಿ" if i == 0 else "gains from many directions"), "source": src("82")})
    return out
