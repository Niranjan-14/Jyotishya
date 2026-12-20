"""Saravali (Kalyana Varma; R. Santhanam, Vol. 2), ch. 34, sl.1-8: the result of each planet that aspects the Lagna,
and sl.8: a planet that owns the Lagna and aspects it gives happiness and wealth (a benefic otherwise helps, a malefic that
does not own it harms).  Re-worded as tendencies; lines on sex are left out."""
import yogas as Y
from dashaphala import KN as PKN, LORD

SRC = ("ಸಾರಾವಳಿ ಅಧ್ಯಾಯ ೩೪", "Saravali Ch. 34")
R = {
 "Sun": ("ಪರಾಕ್ರಮ, ಅರಸನ ಸೇವೆ, ತಂದೆಯ ಕಡೆಯಿಂದ ಧನ", "valour, service to those in power and wealth from the father's side", "ಶೀಘ್ರ ಕೋಪ ಮತ್ತು ಕಠೋರತೆ", "a quick temper and harshness"),
 "Moon": ("ಭಾಗ್ಯ, ವಿನಯ, ಧನ, ಮೃದು ಸ್ವಭಾವ, ಜಲೋತ್ಪನ್ನ ವಸ್ತುಗಳ ವ್ಯಾಪಾರದಿಂದ ಲಾಭ", "good fortune, courtesy, wealth, a soft nature and gains from water products", "", ""),
 "Mars": ("ಧೈರ್ಯದ ಕಾರ್ಯಗಳಲ್ಲಿ ಆಸಕ್ತಿ, ಧರ್ಮನಿಷ್ಠೆ", "a taste for bold undertakings and righteousness", "ಕೋಪ ಮತ್ತು ಸಂಬಂಧಗಳಲ್ಲಿ ಬಿರುಕು", "anger and strained ties"),
 "Mercury": ("ಕಲೆಗಳಲ್ಲಿ ಜ್ಞಾನ ಮತ್ತು ಅದರಿಂದ ಲಾಭ, ಬುದ್ಧಿವಂತಿಕೆ, ಕೀರ್ತಿ, ಗೌರವ", "knowledge of the arts and gain from it, intelligence, fame and honour", "", ""),
 "Jupiter": ("ಧಾರ್ಮಿಕ ಆಚರಣೆ, ಅರಸನ ಗೌರವ, ಕೀರ್ತಿ, ಸಜ್ಜನರು, ಹಿರಿಯರು ಮತ್ತು ಅತಿಥಿಗಳ ಸಹವಾಸ", "devout observances, honour from those in power, fame and the company of good people, elders and guests", "", ""),
 "Venus": ("ಯೌವನ ಕಳೆ, ಧನ ಮತ್ತು ಭೋಗದ ಸುಖ, ಸುಂದರ ರೂಪ", "a youthful air, wealth and pleasure and good looks", "ಭೋಗ ಪ್ರವೃತ್ತಿ ಹೆಚ್ಚಾಗುವ ಸಾಧ್ಯತೆ", "a pull toward indulgence"),
 "Saturn": ("", "", "ಭಾರದ ಹೊರೆ, ಪ್ರಯಾಣ, ಆರೋಗ್ಯ ತೊಂದರೆ, ಕೋಪ, ಸುಖ ಕೊರತೆ, ಶುಚಿತ್ವಕ್ಕೆ ಗಮನ ಬೇಕು", "heavy burdens, travel, health strain, anger, less ease and a need for tidiness"),
}
SEVEN = list(R)


def compute(lons, lagna, lang="en"):
    i = 0 if lang == "kn" else 1
    ch = Y.Chart(lons, lagna)
    out = []
    pn = (lambda p: PKN[p]) if i == 0 else (lambda p: p)
    src = lambda sl: f"{SRC[i]}, {'ಶ್ಲೋ' if i == 0 else 'sl.'} {sl}"
    lord = LORD[lagna]
    for p in SEVEN:
        if ch.house[p] == 1 or not ch.aspects_house(p, 1):
            continue
        gk, ge, ck, ce = R[p]
        ttl = (f"{pn(p)} ಲಗ್ನದ ಮೇಲೆ ದೃಷ್ಟಿ" if i == 0 else f"{p} aspects the Lagna")
        g, c = (gk, ge)[i], (ck, ce)[i]
        if p == lord:  # sl.8: owner of the Lagna aspecting it
            out.append({"kind": "raja", "key": f"sv34_8_{p}", "title": ttl, "text": ("ಲಗ್ನಾಧಿಪತಿಯೇ ದೃಷ್ಟಿ ಬೀರುವುದರಿಂದ ಸುಖ, ಧನ ಮತ್ತು ಅರಸನ ಸಾಮೀಪ್ಯ" if i == 0 else "the Lagna's own lord aspecting it brings comfort, wealth and nearness to those in power"), "source": src("8")})
            continue
        if g:
            out.append({"kind": "raja", "key": f"sv34_{p}", "title": ttl, "text": g, "source": src("1-7")})
        if c:
            out.append({"kind": "care", "key": f"sv34_{p}c", "title": ttl, "text": c + (" — ಎಚ್ಚರ" if i == 0 else ""), "source": src("1-7")})
    return out
