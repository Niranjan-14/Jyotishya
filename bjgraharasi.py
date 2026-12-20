"""Results of each planet (Sun to Saturn) in each sign, from Brihat Jataka (Varahamihira; English translation
with notes by V. Subrahmanya Sastri), Adhyaya XVIII, slokas 1-19, book pp.335-361. The Moon is in Adhyaya XVII.
Lines on imprisonment, beating, disfigurement, teeth, bodily marks, a peaceful end and similar are left out.
Unworthy conduct is shown as an area needing care. All are tendencies."""
import names as N
from dashaphala import KN as PKN

# sign index: 0 Mesha 1 Vrishabha 2 Mithuna 3 Karka 4 Simha 5 Kanya 6 Tula 7 Vrischika 8 Dhanus 9 Makara 10 Kumbha 11 Meena
# each entry: signs -> (good kn, good en, care kn, care en, sloka, page); None for an empty side
def E(g=None, c=None, sl=0, pg=0):
    return (g, c, sl, pg)

SUN = {
 0: E(("ಕೀರ್ತಿ, ಚತುರ, ಸಂಚಾರ ಸ್ವಭಾವ; ಆಯುಧಗಳ ಮೂಲಕ ಜೀವನ", "famous, clever, of wandering habit; livelihood through weapons"), ("ಕಡಿಮೆ ಧನ", "little wealth"), 1, 335),
 1: E(("ಸುಗಂಧ ಮತ್ತು ವಸ್ತ್ರ ವ್ಯಾಪಾರದಿಂದ ಜೀವನ; ವಾದ್ಯ ಸಂಗೀತದಲ್ಲಿ ಕುಶಲ", "livelihood by trading in scents and clothes; skilled in instrumental music"), ("ಸ್ತ್ರೀ ಸಹವಾಸದಲ್ಲಿ ಅಸಕ್ತಿ ಕಡಿಮೆ", "little liking for women's company"), 1, 335),
 2: E(("ವಿದ್ಯಾವಂತ, ಜ್ಯೋತಿಷ್ಯ ಬಲ್ಲವನು, ಧನವಂತ", "learned, versed in astrology, wealthy"), None, 2, 336),
 3: E(("ಶ್ರಮದ ಕೆಲಸ ಮತ್ತು ಇತರರ ವ್ಯವಹಾರಗಳಲ್ಲಿ ತೊಡಗುವುದು; ದೂರ ಪ್ರಯಾಣ", "strenuous work, busy in others' affairs, long journeys"), ("ಕಾಮುಕತೆ ಮತ್ತು ಬಡತನದ ಪ್ರವೃತ್ತಿ", "passion and a leaning to poverty"), 2, 336),
 4: E(("ವನ, ಬೆಟ್ಟ ಮತ್ತು ಗೋಶಾಲೆಗಳ ಸಂಚಾರ; ಬಲಶಾಲಿ ಮತ್ತು ವಿದ್ಯಾವಂತ", "moves about forests, hills and cowsheds; strong and learned"), None, 2, 336),
 5: E(("ಬರವಣಿಗೆ, ಚಿತ್ರಕಲೆ ಮತ್ತು ಗಣಿತದಲ್ಲಿ ಕುಶಲ", "skilled in writing, drawing and mathematics"), None, 2, 336),
 6: E(("ಪಾದಯಾತ್ರೆ ಪ್ರಿಯ; ಚಿನ್ನದ ಕೆಲಸ", "fond of travelling on foot; goldsmith's work"), ("ಮದ್ಯದ ವ್ಯವಹಾರ ಮತ್ತು ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "a pull toward dealing in liquor and unworthy acts"), 3, 338),
 7: E(("ಧೈರ್ಯಶಾಲಿ; ಆಯುಧ ಮತ್ತು ಶಸ್ತ್ರ ಸಾಧನಗಳಲ್ಲಿ ಕುಶಲ", "daring; skilled with weapons and instruments"), ("ಕ್ರೂರ ಸ್ವಭಾವ; ವಿಷ ಸಂಬಂಧಿತ ಕೆಲಸದಿಂದ ಆದಾಯ", "a cruel streak; income through poison-related work"), 3, 338),
 8: E(("ಸಜ್ಜನರ ಗೌರವ, ಧನವಂತ, ಬುದ್ಧಿವಂತ; ವೈದ್ಯ ಅಥವಾ ಕುಶಲಕರ್ಮಿ", "respected by the good, wealthy, intelligent; a physician or an artisan"), None, 3, 338),
 9: E(None, ("ಕಡಿಮೆ ಧನ, ಲೋಭ ಮತ್ತು ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "little wealth, greed and a pull toward unworthy acts"), 3, 338),
 10: E(None, ("ಬಡತನ ಮತ್ತು ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "a leaning to poverty and unworthy acts"), 4, 339),
 11: E(("ಮುತ್ತು ಮೊದಲಾದ ಜಲೋತ್ಪನ್ನ ವಸ್ತುಗಳ ಮಾರಾಟದಿಂದ ಆದಾಯ; ಸ್ತ್ರೀಯರ ಪ್ರೀತಿ", "income from selling water produce such as pearls; liked by women"), None, 4, 339),
}
_MARS_OWN = E(("ರಾಜನ ಗೌರವ, ಸಂಚಾರ, ಸೇನಾನಾಯಕ ಅಥವಾ ವ್ಯಾಪಾರಿ, ಧನವಂತ", "honoured by the ruler, a wanderer, army commander or trader, wealthy"), ("ಪರರ ವಸ್ತುವಿನ ಕಡೆ ಒಲವು", "a pull toward others' belongings"), 5, 341)
_MARS_VEN = E(("ನೀಟಾದ ಉಡುಗೆ; ಕೌಶಲ", "neat dress; adroitness"), ("ಯುವ ಸ್ತ್ರೀಯರ ಪ್ರಭಾವ, ಸ್ನೇಹದಲ್ಲಿ ನಿಷ್ಠೆಯ ಕೊರತೆ, ಪರಸ್ತ್ರೀ ಆಸಕ್ತಿ, ಭೀತಿ ಮತ್ತು ಕಠೋರತೆ", "under young women's influence, little loyalty in friendship, a pull toward others' spouses, timidity and harshness"), 5, 341)
_MARS_MER = E(("ಸಂತಾನ, ಇತರರಿಗೆ ಸಹಾಯ, ಸಂಗೀತ ಮತ್ತು ಯುದ್ಧ ಕಲೆಯಲ್ಲಿ ಕುಶಲ, ನಿರ್ಭೀತ, ಅಧಿಪತಿ", "has sons, helpful to others, skilled in music and warfare, fearless, a lord"), ("ಅಸಹನೆ, ಮಿತ್ರರ ಕೊರತೆ ಮತ್ತು ಜಿಪುಣತನ", "impatience, few friends and stinginess"), 6, 342)
_MARS_JUP = E(("ರಾಜನ ಮಂತ್ರಿ, ಕೀರ್ತಿ, ನಿರ್ಭೀತ", "a ruler's minister, famous, fearless"), ("ಅನೇಕ ಶತ್ರುಗಳು; ಕಡಿಮೆ ಸಂತಾನ", "many opponents; few children"), 7, 343)
MARS = {0: _MARS_OWN, 7: _MARS_OWN, 1: _MARS_VEN, 6: _MARS_VEN, 2: _MARS_MER, 5: _MARS_MER,
 3: E(("ಧನವಂತ, ಸಮುದ್ರ ಯಾತ್ರೆಯಿಂದ ಆದಾಯ, ಬುದ್ಧಿವಂತ", "wealthy, income from sea voyage, intelligent"), ("ದುಷ್ಟ ಪ್ರವೃತ್ತಿಯ ಸಾಧ್ಯತೆ", "a possible lean to ill-will"), 6, 342),
 4: E(None, ("ಧನದ ಕೊರತೆ, ಕಷ್ಟಗಳು, ಅರಣ್ಯ ಸಂಚಾರ; ಕಡಿಮೆ ಪತ್ನಿ ಮತ್ತು ಸಂತಾನ", "lack of wealth, hardships, forest wandering; few wives and children"), 7, 343),
 8: _MARS_JUP, 11: _MARS_JUP,
 10: E(("ತೀಕ್ಷ್ಣ ಬುದ್ಧಿ", "a sharp intellect"), ("ಕಷ್ಟಗಳು, ಬಡತನ, ಅಲೆದಾಟ ಮತ್ತು ಅಸತ್ಯ ಭಾಷಣ", "hardships, poverty, restlessness and untruthful speech"), 7, 343),
 9: E(("ಅಪಾರ ಧನ ಮತ್ತು ಸಂತಾನ", "much wealth and children"), None, 7, 343),
}
_MER_MARS = E(None, ("ಜೂಜು, ಪರರ ಧನ ಅಪಹರಣ, ನಾಸ್ತಿಕತೆ, ಬಡತನ ಮತ್ತು ಅಸತ್ಯ ಭಾಷಣದ ಕಡೆ ಒಲವು", "a pull toward gambling, taking others' wealth, disbelief, poverty and untruthful speech"), 8, 345)
_MER_VEN = E(("ಶಿಕ್ಷಕ, ಪತ್ನಿ ಮತ್ತು ಮಕ್ಕಳು, ಆಸ್ತಿ ಸಂಗ್ರಹಕ್ಕೆ ಆಸಕ್ತಿ, ದಾನಶೀಲ, ತಂದೆತಾಯಿ ಮತ್ತು ಹಿರಿಯರಿಗೆ ಗೌರವ", "a teacher, wife and children, keen on building property, generous, respects parents and elders"), None, 8, 345)
_MER_SAT = E(("ಶಿಲ್ಪ ಕೆಲಸದ ಕಡೆ ಒಲವು", "an inclination to sculptural work"), ("ಇತರರ ಕೆಲಸ ಮಾಡುವುದು, ಬಡತನ, ಸಾಲ ಮತ್ತು ಕೂಲಿ ಕೆಲಸ", "working for others, poverty, debts and labouring work"), 11, 349)
MERCURY = {0: _MER_MARS, 7: _MER_MARS, 1: _MER_VEN, 6: _MER_VEN, 9: _MER_SAT, 10: _MER_SAT,
 2: E(("ಮಾತುಗಾರ, ಶಾಸ್ತ್ರ ಮತ್ತು ಕಲೆಗಳಲ್ಲಿ ವಿದ್ವಾಂಸ, ಮೃದು ಮಾತು; ಭೋಗ ಪ್ರಿಯ", "talkative, learned in sciences and arts, pleasant speech; fond of pleasure"), None, 9, 346),
 3: E(("ನೀರಿನ ಮೂಲಕ ಧನ ಗಳಿಕೆ", "gains wealth through water"), ("ಬಂಧುಗಳ ಅಸಮಾಧಾನ", "displeasure of relatives"), 9, 346),
 4: E(None, ("ಬಡತನ, ಸುಖದ ಕೊರತೆ, ಅಲೆದಾಟ, ಸ್ತ್ರೀಯರಿಂದ ಅಸಮಾಧಾನ ಮತ್ತು ಸ್ವಜನರ ಅವಮಾನ", "poverty, little happiness, restlessness, women's displeasure and insult from his own people"), 10, 347),
 5: E(("ದಾನಶೀಲ, ವಿದ್ವಾಂಸ, ಅನೇಕ ಸದ್ಗುಣಗಳು, ಸುಖ ಜೀವನ, ಕ್ಷಮಾಶೀಲ, ಹೊಸ ಆವಿಷ್ಕಾರದಲ್ಲಿ ಆಸಕ್ತ, ನಿರ್ಭೀತ", "generous, learned, many good qualities, a comfortable life, forgiving, inventive, fearless"), None, 10, 347),
 8: E(("ರಾಜನ ಗೌರವ, ವಿದ್ವಾಂಸ, ಯಾವ ಪಕ್ಷದಲ್ಲೂ ಚೆನ್ನಾಗಿ ವಾದಿಸುವವನು", "honoured by the ruler, learned, argues well on any side"), None, 11, 349),
 11: E(("ಸೇವಕರ ಮೇಲೆ ಪ್ರಭಾವ; ಕರಕುಶಲ ಕೆಲಸದಲ್ಲಿ ಕುಶಲ", "wins over his servants; skilled in handicrafts"), None, 11, 349),
}
_JUP_MARS = E(("ಸೇನಾ ನಾಯಕ, ಅತಿ ಧನವಂತ, ಅನೇಕ ಸಂತಾನ, ದಾನಶೀಲ, ಒಳ್ಳೆಯ ಸೇವಕರು, ಕ್ಷಮಾಶೀಲ, ಧೀರ ಮತ್ತು ಕೀರ್ತಿವಂತ", "a leader of forces, very wealthy, many children, generous, good attendants, forgiving, brave and famous"), None, 12, 350)
_JUP_VEN = E(("ಧನವಂತ, ಮಿತ್ರರು ಮತ್ತು ಪುತ್ರರು, ದಾನಶೀಲ, ಎಲ್ಲರ ಪ್ರೀತಿ", "wealthy, friends and sons, generous, liked by all"), None, 12, 350)
_JUP_MER = E(("ವಸ್ತ್ರ ಮತ್ತು ಸೇವಕರ ಸಮೃದ್ಧಿ, ಅನೇಕ ಪುತ್ರರು ಮತ್ತು ಮಿತ್ರರು, ಮಂತ್ರಿ ಸ್ಥಾನ, ಸುಖಿ", "plenty of clothes and attendants, many sons and friends, a minister's post, happy"), None, 12, 350)
_JUP_CAN = E(("ರತ್ನ, ಪುತ್ರರು, ಧನ, ಪತ್ನಿ, ಪ್ರಭಾವ, ಒಳ್ಳೆಯ ಬುದ್ಧಿ ಮತ್ತು ಎಲ್ಲ ಸೌಕರ್ಯಗಳು", "gems, sons, wealth, wife, influence, good intellect and every comfort"), None, 13, 352)
JUPITER = {0: _JUP_MARS, 7: _JUP_MARS, 1: _JUP_VEN, 6: _JUP_VEN, 2: _JUP_MER, 5: _JUP_MER, 3: _JUP_CAN, 10: _JUP_CAN,
 4: E(("ಸೇನಾ ನಾಯಕ, ಮತ್ತು ಕರ್ಕಾಟಕದ ಫಲಗಳು: ಧನ, ಸಂತಾನ, ಪ್ರಭಾವ, ಒಳ್ಳೆಯ ಬುದ್ಧಿ", "a leader of forces, with the results of Cancer: wealth, children, influence, good intellect"), None, 13, 352),
 8: E(("ರಾಜ, ಮಂತ್ರಿ ಅಥವಾ ಸೇನಾಧಿಪತಿ ಸ್ಥಾನ, ಅಥವಾ ಅಪಾರ ಧನ", "the post of a ruler, minister or commander, or immense wealth"), None, 13, 352),
 11: E(("ರಾಜ, ಮಂತ್ರಿ ಅಥವಾ ಸೇನಾಧಿಪತಿ ಸ್ಥಾನ, ಅಥವಾ ಅಪಾರ ಧನ", "the post of a ruler, minister or commander, or immense wealth"), None, 13, 352),
 9: E(None, ("ಬಡತನ, ಸುಖದ ಕೊರತೆ ಮತ್ತು ಕೀಳು ನಡತೆಯ ಪ್ರವೃತ್ತಿ", "poverty, little happiness and a lean to low conduct"), 13, 352),
}
_VEN_MARS = E(None, ("ಪರಸ್ತ್ರೀ ಸಂಬಂಧದಿಂದ ಧನ ನಷ್ಟ ಮತ್ತು ಕುಟುಂಬಕ್ಕೆ ಅಪಕೀರ್ತಿಯ ಸಂಭವ", "a risk of loss of wealth and family disrepute through entanglements with others' spouses"), 14, 353)
_VEN_OWN = E(("ಸ್ವಂತ ಪರಿಶ್ರಮ ಮತ್ತು ಬುದ್ಧಿಯಿಂದ ಗಳಿಕೆ, ರಾಜನ ಗೌರವ, ಜನರಲ್ಲಿ ಪ್ರಭಾವ, ಕೀರ್ತಿ ಮತ್ತು ಧೈರ್ಯ", "earns by his own effort and intelligence, honoured by the ruler, influential among his people, famous and brave"), None, 14, 353)
_VEN_SAT = E(("ಎಲ್ಲರ ಪ್ರೀತಿ", "liked by all"), ("ಸ್ತ್ರೀಯರ ಪ್ರಭಾವ ಮತ್ತು ಅನುಚಿತ ಸಹವಾಸದ ಕಡೆ ಒಲವು", "under women's influence and a pull toward unsuitable company"), 15, 355)
VENUS = {0: _VEN_MARS, 7: _VEN_MARS, 1: _VEN_OWN, 6: _VEN_OWN, 9: _VEN_SAT, 10: _VEN_SAT,
 2: E(("ರಾಜ ಸಂಬಂಧಿ ಕೆಲಸ (ಉದಾಹರಣೆಗೆ ನ್ಯಾಯವಾದಿ), ಧನವಂತ, ಕಲೆಗಳಲ್ಲಿ ಕುಶಲ", "royal-style work such as law, wealthy, skilled in the arts"), None, 15, 355),
 5: E(None, ("ಅನುಚಿತ ಕಾರ್ಯಗಳ ಕಡೆ ಒಲವು", "a pull toward unworthy acts"), 15, 355),
 3: E(None, ("ದುಃಖ, ಇತರರ ಸಹಾಯ ಕೇಳುವುದು, ಭೀರುತೆ ಮತ್ತು ಅಹಂಕಾರ", "distress, seeking others' help, timidity with arrogance"), 16, 356),
 4: E(("ಸ್ತ್ರೀಯರ ಮೂಲಕ ಧನ, ಸುಂದರ ಪತ್ನಿ", "income through women, a beautiful wife"), ("ಕಡಿಮೆ ಸಂತಾನ", "few sons"), 16, 356),
 8: E(("ಗುಣಗಳಿಗಾಗಿ ಮೆಚ್ಚುಗೆ", "admired for his good qualities"), None, 16, 356),
 11: E(("ವಿದ್ವಾಂಸ, ರಾಜನ ಗೌರವ, ಎಲ್ಲರ ಪ್ರೀತಿ", "learned, honoured by the ruler, liked by all"), None, 16, 356),
}
_SAT_MER = E(None, ("ನಾಚಿಕೆಯ ಕೊರತೆ, ಅಸುಖ, ಬಡತನ ಮತ್ತು ಸಂತಾನದ ಕೊರತೆ; ರಕ್ಷಕ ಅಥವಾ ಪೊಲೀಸ್ ಕೆಲಸ", "little modesty, unhappiness, poverty and few children; guard or police-type work"), 17, 358)
_SAT_JUP = E(("ಜೀವನದ ಉತ್ತರಾರ್ಧದಲ್ಲಿ ಸುಖ; ರಾಜನ ಸಭೆಯಲ್ಲಿ ವಿಶ್ವಾಸಾರ್ಹ ವ್ಯಕ್ತಿ; ಒಳ್ಳೆಯ ಪತ್ನಿ ಮತ್ತು ಪುತ್ರರು, ಧನವಂತ; ನಗರ ಅಥವಾ ಗ್ರಾಮದ ನಾಯಕ", "happiness in the later part of life; a trusted person at a ruler's court; a good wife and sons, wealthy; a leader of a town or village"), None, 19, 361)
_SAT_OWN = E(("ಪಟ್ಟಣದ ಪ್ರಮುಖ ನಾಗರಿಕ, ಸೇನಾ ನಾಯಕ ಅಥವಾ ಗ್ರಾಮ ಮುಖ್ಯಸ್ಥ; ಧನ ಮತ್ತು ಪ್ರತಿಷ್ಠೆ ದೀರ್ಘಕಾಲ ಉಳಿಯುತ್ತದೆ", "an important citizen of a town, army captain or village head; wealth and standing last long"), ("ಪರರ ಸ್ತ್ರೀಯರ ಸಂಗ ಮತ್ತು ಪರರ ಸಂಪತ್ತಿನ ಬಳಕೆ", "company of others' spouses and use of others' wealth"), 19, 361)
SATURN = {0: E(None, ("ಅವಿವೇಕ, ವಂಚನೆ, ಮಿತ್ರರ ಕೊರತೆ ಮತ್ತು ಸದಾ ಅಲೆದಾಟ", "lack of discernment, deceit, few friends and constant wandering"), 17, 358),
 7: E(None, ("ಚಂಚಲತೆ ಮತ್ತು ಕರುಣೆಯ ಕೊರತೆ", "fickleness and little mercy"), 17, 358),
 2: _SAT_MER, 5: _SAT_MER,
 1: E(("ಅನೇಕ ಪತ್ನಿಯರು", "many wives"), ("ಧನ ಕಡಿಮೆ; ಅನುಚಿತ ಸಹವಾಸದ ಕಡೆ ಒಲವು", "little wealth; a pull toward unsuitable company"), 18, 359),
 6: E(("ಕೀರ್ತಿ; ಕುಲದ ಮುಖ್ಯಸ್ಥ, ಪಟ್ಟಣದ ಪ್ರಮುಖ, ಸೇನಾ ನಾಯಕ ಅಥವಾ ಗ್ರಾಮ ಮುಖ್ಯಸ್ಥ; ಧನವಂತ", "famous; head of the clan, a chief of a town, army commander or village head; wealthy"), None, 18, 359),
 3: E(None, ("ಬಡತನ, ಸಂತಾನದ ಕೊರತೆ ಮತ್ತು ಅಜ್ಞಾನ", "poverty, few children and ignorance"), 18, 359),
 4: E(None, ("ಸುಖದ ಕೊರತೆ, ಸಂತಾನದ ಕೊರತೆ ಮತ್ತು ಭಾರ ಹೊರುವ ಕೆಲಸ", "little happiness, few children and burden-carrying work"), 18, 359),
 8: _SAT_JUP, 11: _SAT_JUP, 9: _SAT_OWN, 10: _SAT_OWN}
TAB = {"Sun": SUN, "Mars": MARS, "Mercury": MERCURY, "Jupiter": JUPITER, "Venus": VENUS, "Saturn": SATURN}
ORDER = ["Sun", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]


def compute(lons, lang="en"):
    kn = lang == "kn"
    i = 0 if kn else 1
    out = []
    for p in ORDER:
        s = int(lons[p] // 30) % 12
        deg = lons[p] % 30
        if p == "Sun" and s == 0 and abs(deg - 10) < 1:   # the book excludes the exaltation point
            continue
        e = TAB[p].get(s)
        if not e:
            continue
        g, c, sl, pg = e
        out.append({"planet": PKN[p] if kn else p, "rasi": N.pick(N.RASI_EN, N.RASI_KN, s, lang),
                    "good": g[i] if g else "", "care": c[i] if c else "",
                    "source": f"{'ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ' if kn else 'Brihat Jataka Ch.'} XVIII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"})
    return out
