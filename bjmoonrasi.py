"""Character of the person by the sign the Moon occupies, from Brihat Jataka (Varahamihira; English translation
with notes by V. Subrahmanya Sastri), Adhyaya XVII, slokas 1-12, book pp.318-332.
Body marks, disease and a few unclear or demeaning lines are left out; negative traits appear as areas needing care."""
import names as N

# index = Moon's rasi (0 = Mesha); each: (good kn, good en, care kn, care en), sloka, page
R = [
 (("ಧೈರ್ಯಶಾಲಿ, ಸೇವೆಯಲ್ಲಿ ಚತುರ, ಸಹೋದರರಲ್ಲಿ ಮುಂದಾಳು, ಸುಲಭವಾಗಿ ಸಂತೃಪ್ತ, ಸ್ತ್ರೀಯರಿಗೆ ಪ್ರಿಯ", "courageous, capable in service, first among his brothers, easily pleased, dear to women"),
  ("ಅಭಿಮಾನ, ಆತುರ ಮತ್ತು ಸ್ಥಿರ ಸಂಪತ್ತಿನ ಕೊರತೆ", "pride, rashness and wealth that does not stay fixed"), 1, 318),
 (("ಗಂಭೀರ ನಡೆ, ದಾನಶೀಲ, ಕಷ್ಟ ಸಹಿಸುವ ಶಕ್ತಿ, ಪ್ರಭಾವಿ, ಎಲ್ಲರ ಪ್ರೀತಿ, ಕ್ಷಮಾಶೀಲ, ಸ್ನೇಹದಲ್ಲಿ ದೃಢ; ಬದುಕಿನ ಮಧ್ಯ ಮತ್ತು ಕೊನೆಯ ಭಾಗ ಸುಖಕರ", "a stately bearing, generous, able to bear hardship, influential, liked by all, forgiving, firm in friendship; the middle and later parts of life are happier"),
  ("ಸಹೋದರರಿಂದ ದೂರ ಮತ್ತು ಪಿತ್ರಾರ್ಜಿತದ ಕೊರತೆ; ಹೆಚ್ಚು ಆಹಾರ", "distance from brothers, little patrimony, and heavy eating"), 2, 319),
 (("ವಿದ್ಯಾವಂತ, ಅತಿ ಬುದ್ಧಿವಂತ, ಉಲ್ಲಾಸಿ, ಇತರರ ಮನಸ್ಸನ್ನು ಅರಿಯುವ ಕೌಶಲ, ಮೃದು ಮಾತು, ನೃತ್ಯ ಕಲೆಯಲ್ಲಿ ಕುಶಲ, ಸುಂದರ ರೂಪ, ಸಂದೇಶ ಒಯ್ಯುವ ಕೆಲಸದಲ್ಲಿ ಪಟು", "learned, highly intelligent, cheerful, skilled at reading others' minds, pleasant in address, skilled in dance, good-looking, able as a messenger"),
  ("ಜೂಜಿನ ಕಡೆ ಒಲವು", "a pull toward gambling"), 3, 321),
 (("ಒಳ್ಳೆಯ ಮಿತ್ರ, ದೈವಜ್ಞಾನ ಮತ್ತು ಜ್ಯೋತಿಷ್ಯದಲ್ಲಿ ಪರಿಣತಿ, ದೊಡ್ಡ ಮನೆ ಕಟ್ಟುವವನು, ಜಲ ಪ್ರಿಯ, ಮಧುರ ಮಾತಿಗೆ ಮಣಿಯುವವನು", "a good friend, versed in astrology and divination, builds a large house, fond of water, won over by sweet words"),
  ("ಚಂದ್ರನ ವೃದ್ಧಿ ಕ್ಷಯದಂತೆ ಸಂಪತ್ತಿನ ಏರಿಳಿತ", "wealth that rises and falls like the waxing and waning Moon"), 4, 322),
 (("ಉತ್ಸಾಹಿ, ದಾನಶೀಲ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಸ್ಥಿರ ಮನಸ್ಸು, ಅರಣ್ಯ ಮತ್ತು ಬೆಟ್ಟಗಳ ಪ್ರಿಯ", "energetic, generous, overpowers enemies, a steady mind, fond of forests and hills"),
  ("ಸಣ್ಣ ವಿಷಯಕ್ಕೆ ದೀರ್ಘ ಕಾಲ ಕೋಪ; ಅಹಂಕಾರ", "long-held anger over small matters; conceit"), 5, 323),
 (("ಮೃದು ನಡೆ ಮತ್ತು ಮಾತು, ಸುಖಿ, ಸತ್ಯವಂತ, ಕಲೆಗಳಲ್ಲಿ ಕುಶಲ, ಶಾಸ್ತ್ರಾರ್ಥ ಬಲ್ಲವನು, ಧರ್ಮಶೀಲ, ಒಳ್ಳೆಯ ಬುದ್ಧಿ, ಮನೆಗಳ ಒಡೆಯ, ದಯೆಯ ಮಾತು", "gentle in manner and speech, happy, truthful, skilled in the arts, understands the shastras, virtuous, good intellect, owns houses, kind in speech"),
  ("ಸ್ವದೇಶದಿಂದ ಹೊರಗೆ ಹೋಗುವ ಸಂಭವ", "a likelihood of living away from the native country"), 6, 324),
 (("ದೇವತೆ, ಬ್ರಾಹ್ಮಣರು ಮತ್ತು ಸಾಧುಗಳ ಪೂಜೆ, ವಿದ್ಯಾವಂತ, ಶುದ್ಧ, ವ್ಯಾಪಾರದಲ್ಲಿ ಚತುರ, ಕೈಯಲ್ಲಿ ಸದಾ ಹಣ, ಸಂಚಾರ ಪ್ರಿಯ", "worships the gods, Brahmins and holy men, learned, pure, clever in trade, usually has money at hand, fond of travel"),
  ("ಬಂಧುಗಳಿಗೆ ಸಹಾಯ ಮಾಡಿದರೂ ಅವರಿಂದ ಕೃತಜ್ಞತೆ ಸಿಗದಿರಬಹುದು", "may help relatives and not receive their gratitude"), 7, 325),
 (("ರಾಜನಿಂದ ಗೌರವ", "honoured by the ruler"),
  ("ಬಾಲ್ಯದಲ್ಲಿ ತಂದೆತಾಯಿ ಮತ್ತು ಗುರುಗಳಿಂದ ದೂರ; ಕುಚೇಷ್ಟೆಯ ಸ್ವಭಾವ ಮತ್ತು ತಪ್ಪುಗಳನ್ನು ಮರೆಮಾಚುವ ಪ್ರವೃತ್ತಿ", "separation from parents and teachers early on; a mischievous nature and a tendency to hide faults"), 8, 327),
 (("ತಂದೆಯ ಆಸ್ತಿಯ ಪ್ರಾಪ್ತಿ, ದಾನಶೀಲ, ಕವಿ, ವಾಕ್ಚತುರ, ಶಕ್ತಿವಂತ, ವ್ಯವಹಾರದಲ್ಲಿ ಆಸಕ್ತಿ, ಯಂತ್ರ ಕೌಶಲ, ಕಾನೂನು ಮತ್ತು ಸಂಹಿತೆಗಳ ಜ್ಞಾನ; ಬಲದಿಂದ ಅಲ್ಲ, ಪ್ರೀತಿಯಿಂದ ಒಲಿಸಬಹುದು", "receives the father's property, generous, a poet, eloquent, powerful, keen in business, mechanically skilled, knows laws and codes; to be won by kindness, not force"),
  ("ಬಂಧುಗಳ ಕಡೆ ಅಸಹನೆ", "impatience with relatives"), 9, 328),
 (("ಪತ್ನಿ ಮತ್ತು ಮಕ್ಕಳಿಗೆ ಸಂತೋಷ ಕೊಡುವವನು, ಧಾರ್ಮಿಕ ವಿಷಯಗಳಲ್ಲಿ ಆಸಕ್ತಿ, ಒಮ್ಮೆ ಹೇಳಿದ ಸಲಹೆ ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವವನು, ಎಲ್ಲರ ಪ್ರೀತಿ, ಬಲಶಾಲಿ, ಲೇಖಕ", "pleases wife and sons, interested in religious matters, grasps advice once given, liked by all, strong, an author"),
  ("ಆಲಸ್ಯ, ಜಿಪುಣತನ ಮತ್ತು ನಿರ್ದಯ ಸ್ವಭಾವ", "indolence, miserliness and a relentless streak"), 10, 329),
 (("ಹೂವು ಮತ್ತು ಸುಗಂಧ ಪ್ರಿಯ, ಒಳ್ಳೆಯ ಮಿತ್ರರು; ಬಿದ್ದ ಮೇಲೆ ಮತ್ತೆ ಏರುವವನು", "fond of flowers and perfumes, good friends; rises again after a fall"),
  ("ಕಠಿಣ ಮನಸ್ಸು, ಪರರ ಸಂಪತ್ತಿನ ಬಳಕೆ, ಪರಸ್ತ್ರೀ ಆಸಕ್ತಿ, ಧನ ಲಾಭ ನಷ್ಟಗಳ ಏರಿಳಿತ ಮತ್ತು ಮಾತು ಉಳಿಸಿಕೊಳ್ಳದಿರುವ ಪ್ರವೃತ್ತಿ", "a hard heart, use of others' wealth, a pull toward others' spouses, swings of gain and loss, and a tendency not to keep promises"), 11, 330),
 (("ಪತ್ನಿ ಮತ್ತು ಮಕ್ಕಳ ಮೇಲೆ ಪ್ರೀತಿ, ವಿದ್ವಾಂಸ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ಸುಂದರ ಕಣ್ಣು, ಮುತ್ತು ಮತ್ತು ಸಮುದ್ರೋತ್ಪನ್ನ ವಸ್ತುಗಳ ಮೂಲಕ ಧನ ಅಥವಾ ಪರರ ಸಂಪತ್ತಿನಿಂದ ಜೀವನ; ಗುಪ್ತ ನಿಧಿ ಭೋಗ", "loves wife and children, learned, overcomes enemies, handsome eyes, gains from pearls and sea produce or lives on others' wealth; may come by hidden treasure"),
  ("ಸ್ತ್ರೀಯರ ಮಾತಿಗೆ ಮಣಿಯುವ ಸ್ವಭಾವ", "yielding to women's wishes"), 12, 332),
]


def compute(lons, lang="en", sign=None):
    kn = lang == "kn"
    i = 0 if kn else 1
    s = int(lons["Moon"] // 30) % 12 if sign is None else sign
    g, c, sl, pg = R[s]
    return {"rasi": N.pick(N.RASI_EN, N.RASI_KN, s, lang), "good": g[i], "care": c[i],
            "source": f"{'ಬೃಹಜ್ಜಾತಕ ಅಧ್ಯಾಯ' if kn else 'Brihat Jataka Ch.'} XVII, {'ಶ್ಲೋ' if kn else 'sl.'} {sl}, {'ಪು.' if kn else 'p.'} {pg}"}
