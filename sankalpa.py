"""Sankalpa text from the day's panchanga elements (Ontikoppal or Drik, as chosen by the caller).

The fixed opening (Brahma's second parardha, Shweta Varaha kalpa, Vaivasvata manvantara, Kali yuga first pada,
Jambudvipa, Bharatavarsha, Bharatakhanda) is the common smarta form. The Srisailam direction and the river line
differ between regions and sampradayas, so the text is returned as an editable draft."""
import math
from datetime import datetime

import cal
import names as N
import panchang as P

VARA_KN = ["ಭಾನು", "ಇಂದು", "ಭೌಮ", "ಸೌಮ್ಯ", "ಗುರು", "ಭೃಗು", "ಸ್ಥಿರ"]
VARA_EN = ["Bhanu", "Indu", "Bhauma", "Saumya", "Guru", "Bhrigu", "Sthira"]
TITHI_LOC_KN = ["ಪ್ರತಿಪದಿ", "ದ್ವಿತೀಯಾಯಾಂ", "ತೃತೀಯಾಯಾಂ", "ಚತುರ್ಥ್ಯಾಂ", "ಪಂಚಮ್ಯಾಂ", "ಷಷ್ಠ್ಯಾಂ", "ಸಪ್ತಮ್ಯಾಂ", "ಅಷ್ಟಮ್ಯಾಂ",
                "ನವಮ್ಯಾಂ", "ದಶಮ್ಯಾಂ", "ಏಕಾದಶ್ಯಾಂ", "ದ್ವಾದಶ್ಯಾಂ", "ತ್ರಯೋದಶ್ಯಾಂ", "ಚತುರ್ದಶ್ಯಾಂ"]
TITHI_LOC_EN = ["Pratipadi", "Dvitiyayam", "Tritiyayam", "Chaturthyam", "Panchamyam", "Shashthyam", "Saptamyam",
                "Ashtamyam", "Navamyam", "Dashamyam", "Ekadashyam", "Dvadashyam", "Trayodashyam", "Chaturdashyam"]
SRISAILAM = (16.0743, 78.8684)
DIRS_KN = ["ಉತ್ತರ", "ಈಶಾನ್ಯ", "ಪೂರ್ವ", "ಆಗ್ನೇಯ", "ದಕ್ಷಿಣ", "ನೈಋತ್ಯ", "ಪಶ್ಚಿಮ", "ವಾಯವ್ಯ"]
DIRS_EN = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"]
PURPOSE = {  # key: (kn, en)
    "general": None,
    "satyanarayana": ("ಶ್ರೀ ಸತ್ಯನಾರಾಯಣ ಪೂಜಾಂ ಕರಿಷ್ಯೇ", "Shri Satyanarayana pujam karishye"),
    "ganapati": ("ಶ್ರೀ ಮಹಾಗಣಪತಿ ಪೂಜಾಂ ಕರಿಷ್ಯೇ", "Shri Mahaganapati pujam karishye"),
    "vastu": ("ಗೃಹ ಪ್ರವೇಶ ನಿಮಿತ್ತಂ ವಾಸ್ತು ಶಾಂತಿಂ ಕರಿಷ್ಯೇ", "griha pravesha nimittam vastu shantim karishye"),
    "navagraha": ("ನವಗ್ರಹ ಶಾಂತಿಂ ಕರಿಷ್ಯೇ", "navagraha shantim karishye"),
}


def _dir(lat, lon, kn):
    la1, lo1, la2, lo2 = map(math.radians, (SRISAILAM[0], SRISAILAM[1], lat, lon))
    y = math.sin(lo2 - lo1) * math.cos(la2)
    x = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1)
    b = (math.degrees(math.atan2(y, x)) + 360) % 360
    return (DIRS_KN if kn else DIRS_EN)[int((b + 22.5) // 45) % 8]


def _at(lst, dt):
    for e in lst:
        if datetime.fromisoformat(e["end_iso"]) > dt:
            return e
    return lst[-1]


def build(dt: datetime, lat, lon, tz_name, lang="en", system="ontikoppal", place_name="", gotra="", name="",
          purpose="general", custom=""):
    kn = lang == "kn"
    tzn = dt.tzinfo.key if hasattr(dt.tzinfo, "key") else tz_name
    day = dt.date()
    sr = datetime.fromisoformat(f"{day.isoformat()}T{P.compute(day, lat, lon, tz_name, 'en', system=system)['sunrise']}:00").replace(tzinfo=dt.tzinfo)
    if dt < sr:  # before sunrise the panchanga day is the previous one
        from datetime import timedelta
        day = day - timedelta(days=1)
    d = P.compute(day, lat, lon, tz_name, lang, system=system)
    t, nk, yg, kr = _at(d["tithi"], dt), _at(d["nakshatra"], dt), _at(d["yoga"], dt), _at(d["karana"], dt)
    kr = dict(kr, name=kr["name"].split(" (")[0])
    tn = t["number"]
    k = (tn - 1) % 15 + 1
    krishna = tn > 15
    if k == 15:
        loc = ("ಅಮಾವಾಸ್ಯಾಯಾಂ" if kn else "Amavasyayam") if krishna else ("ಪೌರ್ಣಮಾಸ್ಯಾಂ" if kn else "Paurnamasyam")
    else:
        loc = (TITHI_LOC_KN if kn else TITHI_LOC_EN)[k - 1]
    vara = (VARA_KN if kn else VARA_EN)[d["vara"]["number"]]
    paksha = ("ಕೃಷ್ಣ" if krishna else "ಶುಕ್ಲ") if kn else ("Krishna" if krishna else "Shukla")
    adhika = d["adhika_masa"]
    masa = d["masa"] if not adhika else (("ಅಧಿಕ " if kn else "Adhika ") + d["masa"])
    e = (lambda a, b: a if kn else b)
    direction = _dir(lat, lon, kn)
    parts = {
        "samvatsara": d["samvatsara"], "ayana": d["ayana"], "ritu": d["ritu"], "masa": masa, "paksha": paksha,
        "tithi": t["name"], "vara": vara, "nakshatra": nk["name"], "yoga": yg["name"], "karana": kr["name"],
        "panchanga_date": day.isoformat(), "adhika_masa": adhika,
    }
    region = e(f"ಶ್ರೀಶೈಲಸ್ಯ {direction} ಪ್ರದೇಶೇ ಕೃಷ್ಣಾ ಕಾವೇರ್ಯೋಃ ಮಧ್ಯದೇಶೇ",
               f"Shrishailasya {direction} pradeshe Krishna-Kaveryoh madhyadeshe")
    where = e(f"{place_name} ಕ್ಷೇತ್ರೇ ", f"{place_name} kshetre ") if place_name else ""
    ay = d["ayana"]
    ayana_loc = ay + "ೇ" if kn else (ay[:-1] + "e" if ay.endswith("a") else ay + "e")
    ritu_loc = d["ritu"] + e(" ಋತೌ", " ritau")
    head = e("ಶ್ರೀ ಗೋವಿಂದ ಗೋವಿಂದ ಗೋವಿಂದ । ಶ್ರೀಮದ್ಭಗವತೋ ಮಹಾಪುರುಷಸ್ಯ ವಿಷ್ಣೋರಾಜ್ಞಯಾ ಪ್ರವರ್ತಮಾನಸ್ಯ ಅದ್ಯ ಬ್ರಹ್ಮಣಃ ದ್ವಿತೀಯ ಪರಾರ್ಧೇ "
             "ಶ್ವೇತವರಾಹ ಕಲ್ಪೇ ವೈವಸ್ವತ ಮನ್ವಂತರೇ ಕಲಿಯುಗೇ ಪ್ರಥಮ ಪಾದೇ ಜಂಬೂದ್ವೀಪೇ ಭರತವರ್ಷೇ ಭರತಖಂಡೇ ಮೇರೋಃ ದಕ್ಷಿಣ ದಿಗ್ಭಾಗೇ ",
             "Shri Govinda Govinda Govinda. Shrimad-bhagavato mahapurushasya Vishnor-ajnaya pravartamanasya adya Brahmanah "
             "dvitiya parardhe Shvetavaraha kalpe Vaivasvata manvantare Kaliyuge prathama pade Jambudvipe Bharatavarshe "
             "Bharatakhande Meroh dakshina digbhage ")
    mid = e(f"ಶೋಭನ ಗೃಹೇ ಸಮಸ್ತ ದೇವತಾ ಬ್ರಾಹ್ಮಣ ಹರಿಹರ ಗುರುಚರಣ ಸನ್ನಿಧೌ ಅಸ್ಮಿನ್ ವರ್ತಮಾನೇ ವ್ಯಾವಹಾರಿಕೇ ಚಾಂದ್ರಮಾನೇನ "
            f"ಪ್ರಭವಾದಿ ಷಷ್ಟಿ ಸಂವತ್ಸರಾಣಾಂ ಮಧ್ಯೇ {d['samvatsara']} ನಾಮ ಸಂವತ್ಸರೇ {ayana_loc} {ritu_loc} {masa} ಮಾಸೇ {paksha} ಪಕ್ಷೇ "
            f"{loc} ಶುಭತಿಥೌ {vara} ವಾಸರ ಯುಕ್ತಾಯಾಂ {nk['name']} ನಕ್ಷತ್ರ ಯುಕ್ತಾಯಾಂ {yg['name']} ಯೋಗ {kr['name']} ಕರಣ "
            f"ಏವಂ ಗುಣ ವಿಶೇಷಣ ವಿಶಿಷ್ಟಾಯಾಂ ಅಸ್ಯಾಂ ಶುಭತಿಥೌ ",
            f"shobhana grihe samasta devata brahmana harihara guru-charana sannidhau asmin vartamane vyavaharike chandramanena "
            f"prabhavadi shashti samvatsaranam madhye {d['samvatsara']} nama samvatsare {ayana_loc} {ritu_loc} {masa} mase "
            f"{paksha} pakshe {loc} shubhatithau {vara} vasara yuktayam {nk['name']} nakshatra yuktayam {yg['name']} yoga "
            f"{kr['name']} karana evam guna vishesana vishishtayam asyam shubhatithau ")
    who = ""
    if gotra or name:
        who = e(f"{gotra} ಗೋತ್ರಸ್ಯ {name} ಶರ್ಮಣಃ ", f"{gotra} gotrasya {name} sharmanah ")
    tail = e("ಮಮ ಉಪಾತ್ತ ಸಮಸ್ತ ದುರಿತ ಕ್ಷಯದ್ವಾರಾ ಶ್ರೀ ಪರಮೇಶ್ವರ ಪ್ರೀತ್ಯರ್ಥಂ ",
             "mama upatta samasta durita kshayadvara Shri Parameshvara prityartham ")
    pr = PURPOSE.get(purpose)
    goal = (pr[0] if kn else pr[1]) if pr else (custom.strip() or e("(ಕಾರ್ಯ) ಕರಿಷ್ಯೇ", "(karya) karishye"))
    text = head + region + " " + where + mid + who + tail + goal
    return {"text": text, "parts": parts, "tithi_end": t["end"], "nakshatra_end": nk["end"],
            "note": e("ಇದು ಸಾಮಾನ್ಯ ಸ್ಮಾರ್ತ ರೂಪದ ಕರಡು. ಶ್ರೀಶೈಲ ದಿಕ್ಕು, ನದಿ ಸಾಲು ಮತ್ತು ಸಂಪ್ರದಾಯ ವ್ಯತ್ಯಾಸಗಳನ್ನು ಪುರೋಹಿತರು ಪರಿಶೀಲಿಸಿ ತಿದ್ದಿ ಬಳಸಿ.",
                      "A draft in the common smarta form. The Srisailam direction, river line and sampradaya "
                      "variations should be checked and edited by the purohit before use.")}
