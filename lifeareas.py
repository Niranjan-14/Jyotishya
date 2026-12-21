"""Life-areas summary: one plain line and one practical habit for each of the 12 houses.
Built from the app's own house-strength (bhavabala) and house-lord (bhavesha) results. The area names, linking
sentences and habits are practical suggestions written for the app, not verses; wording is tendencies only."""

AREA = {
 1: ("ದೇಹ ಮತ್ತು ಆರೋಗ್ಯ", "Self and health"),
 2: ("ಧನ ಮತ್ತು ಕುಟುಂಬ", "Money and family"),
 3: ("ಪ್ರಯತ್ನ ಮತ್ತು ಸಹೋದರರು", "Effort and siblings"),
 4: ("ಮನೆ ಮತ್ತು ಮನಃಶಾಂತಿ", "Home and peace of mind"),
 5: ("ವಿದ್ಯೆ, ಸೃಜನಶೀಲತೆ ಮತ್ತು ಸಂತಾನ", "Learning, creativity and children"),
 6: ("ಉದ್ಯೋಗ, ಸೇವೆ ಮತ್ತು ಅಡೆತಡೆ", "Work, service and obstacles"),
 7: ("ದಾಂಪತ್ಯ ಮತ್ತು ಪಾಲುದಾರಿಕೆ", "Partnerships"),
 8: ("ಹಠಾತ್ ಬದಲಾವಣೆ ಮತ್ತು ಗುಪ್ತ ವಿಷಯ", "Sudden change and hidden matters"),
 9: ("ಭಾಗ್ಯ ಮತ್ತು ಮಾರ್ಗದರ್ಶನ", "Fortune and guidance"),
 10: ("ವೃತ್ತಿ ಮತ್ತು ಸ್ಥಾನ", "Career and standing"),
 11: ("ಲಾಭ ಮತ್ತು ಮಿತ್ರರು", "Gains and friends"),
 12: ("ವೆಚ್ಚ ಮತ್ತು ವಿಶ್ರಾಂತಿ", "Expenses and rest"),
}

# house: (habit when strong, habit otherwise) each (kn, en)
HABIT = {
 1: (("ಬೆಳಗಿನ ದಿನಚರಿಯನ್ನು ನಿಯಮಿತವಾಗಿ ಮುಂದುವರಿಸಿ; ಅದೇ ನಿಮ್ಮ ಶಕ್ತಿಯ ಆಧಾರ.", "Keep your morning routine steady; it is what holds your energy up."),
     ("ನಿದ್ರೆಗೆ ಒಂದು ನಿಗದಿತ ಸಮಯ ಮತ್ತು ದಿನಕ್ಕೆ 20 ನಿಮಿಷ ನಡಿಗೆ ಅಥವಾ ವ್ಯಾಯಾಮ ಇರಿಸಿ.", "Fix one sleep time and a 20-minute walk or exercise each day.")),
 2: (("ಆದಾಯ ಬಂದ ದಿನವೇ ನಿಗದಿತ ಭಾಗ ಉಳಿತಾಯಕ್ಕೆ ಇಡಿ, ಉಳಿದದ್ದನ್ನು ನಿಶ್ಚಿಂತೆಯಿಂದ ಬಳಸಿ.", "Set aside a fixed share the day income arrives, then spend the rest freely."),
     ("ಸಂಬಳದ ದಿನವೇ ಉಳಿತಾಯ ವರ್ಗಾವಣೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿರಲಿ; ತಿಂಗಳಿಗೊಮ್ಮೆ ಖರ್ಚು ಪರಿಶೀಲಿಸಿ.", "Automate a savings transfer on salary day and review spending once a month.")),
 3: (("ಮುಂದೂಡುತ್ತಿದ್ದ ಒಂದು ಧೈರ್ಯದ ಕಾರ್ಯವನ್ನು ಈ ತಿಂಗಳು ಆರಂಭಿಸಿ.", "Start one bold task you have been postponing, this month."),
     ("ಪ್ರತಿದಿನ ಒಂದು ಸಣ್ಣ ಯೋಜಿತ ಪ್ರಯತ್ನ ಮಾಡಿ; ವಾರಕ್ಕೊಮ್ಮೆ ಸಹೋದರ ಅಥವಾ ಮಿತ್ರರೊಂದಿಗೆ ಮಾತನಾಡಿ.", "Make one small planned effort daily and talk to a sibling or friend every week.")),
 4: (("ಮನೆಯ ಸಮಯವನ್ನು ಕಾಪಾಡಿ: ದಿನಕ್ಕೆ ಒಂದು ಊಟ ಮೊಬೈಲ್ ಇಲ್ಲದೆ ಎಲ್ಲರೊಂದಿಗೆ.", "Protect time at home: one meal a day together, phones away."),
     ("ಮನೆಯಲ್ಲಿ ದಿನಕ್ಕೆ ಸ್ವಲ್ಪ ಶಾಂತ ಸಮಯ ಇರಿಸಿ; ವಾರಕ್ಕೊಂದು ಮನೆಯ ಚಿಂತೆಯನ್ನು ಬಗೆಹರಿಸಿ.", "Keep a little quiet time at home daily and settle one household worry each week.")),
 5: (("ಕಲಿಕೆ ಅಥವಾ ಸೃಜನಶೀಲ ಕೆಲಸಕ್ಕೆ ಮತ್ತು ಮಕ್ಕಳೊಂದಿಗೆ ನಿಯಮಿತ ಸಮಯ ಕೊಡಿ.", "Give regular time to learning or creating, and to children."),
     ("ಕಲಿಕೆ ಅಥವಾ ಹವ್ಯಾಸಕ್ಕೆ ದಿನಕ್ಕೆ 20 ನಿಮಿಷ ಕೊಡಿ; ಮಕ್ಕಳೊಂದಿಗೆ ತಾಳ್ಮೆ ಮತ್ತು ನಿರಂತರತೆ ಇರಲಿ.", "Give 20 minutes daily to learning or a hobby, and be patient and consistent with children.")),
 6: (("ಒಂದು ಕೆಲಸದ ಕೌಶಲ್ಯವನ್ನು ಬೆಳೆಸುತ್ತಿರಿ; ಅದು ನಿಮ್ಮ ಬಲ.", "Keep building one work skill; it is your strength."),
     ("ದಿನದ ಕೆಲಸದ ಪಟ್ಟಿ ಬರೆದು ಕಠಿಣವಾದದ್ದನ್ನು ಮೊದಲು ಮುಗಿಸಿ; ಇತರರ ಕೆಲಸ ಹೆಚ್ಚು ಹೊರಬೇಡಿ.", "Write a short daily task list, finish the hardest first, and avoid taking on others' work.")),
 7: (("ವಾರಕ್ಕೊಮ್ಮೆ ಸಂಗಾತಿಯೊಂದಿಗೆ ಮನಬಿಚ್ಚಿ ಮಾತನಾಡುವ ಅಭ್ಯಾಸ ಮುಂದುವರಿಸಿ.", "Keep your weekly open talk with your partner."),
     ("ವಾರಕ್ಕೊಮ್ಮೆ ಸಂಗಾತಿಯೊಂದಿಗೆ ಕುಳಿತು ಮಾತನಾಡಿ; ಮೊದಲು ಕೇಳಿ, ಶಾಂತವಾಗಿ ಹೇಳಿ.", "Sit down with your partner weekly; listen first, speak calmly.")),
 8: (("ವರ್ಷಕ್ಕೊಮ್ಮೆ ಆರೋಗ್ಯ ತಪಾಸಣೆ ಮತ್ತು ಸಣ್ಣ ತುರ್ತು ನಿಧಿ ಇರಲಿ.", "Keep a yearly health check-up and a small emergency fund."),
     ("ವರ್ಷಕ್ಕೊಮ್ಮೆ ಆರೋಗ್ಯ ತಪಾಸಣೆ ಮಾಡಿಸಿ, ಸಣ್ಣ ತುರ್ತು ನಿಧಿ ಕೂಡಿಸಿ; ಅಪಾಯದ ಅಡ್ಡದಾರಿ ಬೇಡ.", "Get a yearly health check-up, build a small emergency fund, and avoid risky shortcuts.")),
 9: (("ಪೂಜೆ ಅಥವಾ ಅಧ್ಯಯನದ ಕ್ರಮ ಮುಂದುವರಿಸಿ; ದೊಡ್ಡ ನಿರ್ಧಾರಕ್ಕೆ ಮುನ್ನ ಹಿರಿಯರ ಸಲಹೆ ಪಡೆಯಿರಿ.", "Keep your prayer or study routine and take an elder's advice before big decisions."),
     ("ದಿನಕ್ಕೆ ಸ್ವಲ್ಪ ಸಮಯ ಪೂಜೆ ಅಥವಾ ಓದಿಗೆ ಮೀಸಲಿಡಿ; ದೊಡ್ಡ ನಿರ್ಧಾರಕ್ಕೆ ಮುನ್ನ ವಿಶ್ವಾಸಿ ಹಿರಿಯರನ್ನು ಕೇಳಿ.", "Set aside a little daily time for prayer or reading and ask a trusted elder before big decisions.")),
 10: (("ತೃಪ್ತಿಯಿಂದ ಮುಂದುವರಿಯಬಹುದಾದ ಕೆಲಸವನ್ನು ಆರಿಸಿ; ಪ್ರಾಮಾಣಿಕತೆಯೇ ನಿಮ್ಮ ಹೆಸರು.", "Choose work you can stay content in; let honesty be your name."),
      ("ವರ್ಷದ ಒಂದು ವೃತ್ತಿ ಗುರಿಯನ್ನು ಬರೆದಿಡಿ; ಪ್ರತಿ ತಿಂಗಳು ಒಂದು ಹೆಜ್ಜೆ ಇಡಿ.", "Write one career goal for the year and take one step each month.")),
 11: (("ಕೆಲವು ಒಳ್ಳೆಯ ಗೆಳೆತನಗಳನ್ನು ಪೋಷಿಸಿ ಮತ್ತು ಅವರೊಂದಿಗೆ ಕಲಿಯುತ್ತಿರಿ.".replace("ಒಳ್ಳೆಯ", "ಉತ್ತಮ"), "Nurture a few good friendships and keep learning with them."),
      ("ಕೆಲವು ಸ್ಥಿರ ಗೆಳೆತನಗಳನ್ನು ಕಾಪಾಡಿ; ತ್ವರಿತ ಲಾಭದ ಹಿಂದೆ ಹೋಗಬೇಡಿ.", "Keep a few steady friendships and do not chase quick gains.")),
 12: (("ಖರ್ಚನ್ನು ಮುಂಚೆಯೇ ಯೋಜಿಸಿ ಮತ್ತು ವಾರಕ್ಕೊಂದು ದಿನ ನಿಜವಾದ ವಿಶ್ರಾಂತಿ ಇರಲಿ.", "Plan spending ahead and keep one real rest day a week."),
      ("ತಿಂಗಳ ಖರ್ಚಿಗೆ ಮಿತಿ ಇರಿಸಿ, ಸಮಯಕ್ಕೆ ಮಲಗಿ; ಹಠಾತ್ ಪ್ರಯಾಣ ಅಥವಾ ಖರೀದಿ ತಪ್ಪಿಸಿ.", "Set a monthly spending limit, sleep on time, and avoid impulse travel or purchases.")),
}

STAT = {
 "strong": ("ಈ ವಿಷಯಕ್ಕೆ ಸಹಜ ಬೆಂಬಲ ಇದೆ.", "This area has natural support."),
 "mixed": ("ಈ ವಿಷಯದಲ್ಲಿ ಬೆಂಬಲ ಇದೆ, ಆದರೆ ಸ್ವಲ್ಪ ಪ್ರಯತ್ನವೂ ಬೇಕು.", "This area has support, but it also needs some effort."),
 "weak": ("ಈ ವಿಷಯದಲ್ಲಿ ನಿರಂತರ ಪ್ರಯತ್ನ ಮತ್ತು ತಾಳ್ಮೆ ಬೇಕು.", "This area needs steady effort and patience."),
}


NEG = ("blunt by nature", "frugal to a fault", "hesitant in speaking before assemblies", "income and means fluctuate",
       "relies on others' resources", "restless by nature", "rivalry from own community", "tendency to anger",
       "tendency to greed", "unsteady mind", "wishes are not easily fulfilled", "work under others")
NEUTRAL = ("tends to live away from home", "detached outlook", "gain through rivals or competition")


def _split(e, en_e):
    """Sort the house-lord traits into favourable, neutral and care. Uses the English list to judge each trait,
    so the same trait lands in the same group in Kannada."""
    g = list(e.get("good", []))
    c = list(e.get("care", []))
    ref = list(en_e.get("good", [])) if en_e else g
    if len(ref) != len(g):
        return g, [], c
    good, note = [], []
    for t, r in zip(g, ref):
        if r in NEG:
            c.append(t)
        elif r in NEUTRAL:
            note.append(t)
        else:
            good.append(t)
    return good, note, c


def compute(c, lang="en", en_bhavesha=None):
    kn = lang == "kn"
    i = 0 if kn else 1
    bb = {x["house"]: x for x in c.get("bhavabala") or []}
    be = {x["house"]: x for x in c.get("bhavesha") or []}
    ben = {x["house"]: x for x in (en_bhavesha or c.get("bhavesha") or [])}
    out = []
    for h in range(1, 13):
        b = bb.get(h)
        if not b:
            continue
        st = b["status"]
        e = be.get(h)
        link = ""
        if e:
            lh = e["in_house"]
            if lh == h:
                link = (f"ಇದರ ಅಧಿಪ {e['lord']} ಇದೇ ಭಾವದಲ್ಲಿ ಇರುವುದರಿಂದ ಈ ವಿಷಯ ನಿಮ್ಮ ಜೀವನದಲ್ಲಿ ಪ್ರಮುಖವಾಗಿದೆ." if kn else
                        f"Its lord {e['lord']} sits in this same house, so this area stands out in your life.")
            else:
                a2 = AREA[lh][i]
                link = (f"ಇದರ ಅಧಿಪ {e['lord']} {lh}ನೇ ಭಾವದಲ್ಲಿ ({a2}) ಇರುವುದರಿಂದ ಈ ಎರಡು ವಿಷಯಗಳು ಪರಸ್ಪರ ಬೆಸೆದಿವೆ." if kn else
                        f"Its lord {e['lord']} sits in your {lh}{'th' if lh not in (1,2,3,22) else ('st' if lh==1 else 'nd' if lh==2 else 'rd')} house ({a2}), so the two areas are linked.")
        good, note, care = _split(e, ben.get(h)) if e else ([], [], [])
        good, note, care = good[:3], note[:2], care[:3]
        out.append({
            "house": h, "area": AREA[h][i], "status": st,
            "line": STAT[st][i], "link": link, "good": good, "note": note, "care": care,
            "habit": HABIT[h][0 if st == "strong" else 1][i],
        })
    return out
