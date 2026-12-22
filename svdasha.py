"""What each planet's dasha brings by the house it sits in, from Sarvartha Chintamani (Venkatesha Sharma; J. N. Bhasin's
translation, Ranjan Publications), the chapters on the ruling periods of the planets (Sun to Ketu).
Only the results the book states for a single house are used; where the book gives a house no separate line, nothing is
shown for it.  Lines on death are left out, and everything is worded as a tendency or an area needing care.
H[planet][house] = (good_kn, good_en, care_kn, care_en); an empty string means the book gives none."""
from dashaphala import KN as PKN

E = ""
H = {
 "Sun": {
  2: (E, E, "ಮಾತು, ಕುಟುಂಬ ಸಂಪತ್ತು, ಬಂಧು-ಮಿತ್ರರೊಂದಿಗೆ ಭಿನ್ನಾಭಿಪ್ರಾಯ, ಆಡಳಿತದ ಅಸಮಾಧಾನ ಮತ್ತು ಕೋಪದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "speech, family wealth, differences with friends and relatives, displeasure of authority and anger"),
  3: ("ತಾಳ್ಮೆ, ಸುಖ ಮತ್ತು ಆಡಳಿತದಿಂದ ಗೌರವ", "patience, happiness and honour from authority", "ಸಹೋದರನೊಂದಿಗೆ ಭಿನ್ನಾಭಿಪ್ರಾಯ", "a rift with a brother"),
  4: (E, E, "ಭೂಮಿ, ಸುಖ, ಸಂಪತ್ತು, ಸೇವಕರು, ಸ್ಥಾನ ಮತ್ತು ವಾಹನದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ; ಕಳ್ಳತನ, ವಿಷ ಮತ್ತು ಅಗ್ನಿಯಿಂದ ರಕ್ಷಣೆ", "land, comfort, wealth, servants, position and vehicles; protection against theft, poison and fire"),
  5: (E, E, "ಮನಸ್ಸಿನ ಗೊಂದಲ, ಆಡಳಿತದಿಂದ ಅಪಕೀರ್ತಿ, ಸುಖ ಕಡಿಮೆಯಾಗುವುದು ಮತ್ತು ಕಾರ್ಯದಲ್ಲಿ ಅಡೆತಡೆ", "a confused mind, ill repute with authority, less comfort and frustration in actions"),
  6: (E, E, "ಹೊಟ್ಟೆ ನೋವು, ಮೂತ್ರ ಮತ್ತು ಮಧುಮೇಹದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "colic, urinary health and blood sugar"),
  7: (E, E, "ಸಂಗಾತಿಯ ಆರೋಗ್ಯ ಮತ್ತು ಆಹಾರ ಶುದ್ಧತೆ", "the spouse's health and the quality of food"),
  8: (E, E, "ದೇಹಾರೋಗ್ಯ, ಅಗ್ನಿ, ಜ್ವರ, ಕಣ್ಣು, ಕೆಮ್ಮು ಮತ್ತು ಉದರ ಬಾಧೆ, ಹಾಗೂ ಸ್ಥಾನ ಬದಲಾವಣೆ", "body health, fire, fever, eyes, cough and stomach upsets, and a change of position"),
  9: (E, E, "ಮನಸ್ಸಿನ ಗೊಂದಲ, ಆಡಳಿತದಿಂದ ಅಪಕೀರ್ತಿ ಮತ್ತು ಕಾರ್ಯದಲ್ಲಿ ಅಡೆತಡೆ", "a confused mind, ill repute with authority and frustration in actions"),
  10: ("ಅಧಿಕಾರ, ಸಂಪತ್ತು, ಲಾಭ, ತಾಳ್ಮೆ, ಕಾರ್ಯ ಸಿದ್ಧಿ, ಕೀರ್ತಿ, ವ್ಯಾಜ್ಯದಲ್ಲಿ ಜಯ ಮತ್ತು ಆಡಳಿತದಿಂದ ಗೌರವ", "authority, wealth, gains, patience, success in undertakings, fame, success in disputes and honour from those in power", E, E),
  11: ("ಸಂಪತ್ತು, ದಾನ ಕಾರ್ಯ, ಕಾರ್ಯ ಸಿದ್ಧಿ, ಸಂಗಾತಿ-ಮಕ್ಕಳ ಸುಖ, ವಾಹನ, ಆಭರಣ ಮತ್ತು ಉತ್ತಮ ಆರೋಗ್ಯ", "wealth, charity, success in undertakings, comfort from spouse and children, vehicles, ornaments and good health", E, E),
  12: (E, E, "ದುಃಖ, ನಷ್ಟ, ಆರೋಗ್ಯ, ಜಗಳ, ಪ್ರಯಾಣ, ಕಾಲಿನ ತೊಂದರೆ ಮತ್ತು ಸಭೆಗಳಲ್ಲಿ ವಿರೋಧ", "sorrow, losses, health, quarrels, travel, trouble in the feet and opposition in gatherings"),
 },
 "Moon": {
  2: ("ಸಂಪತ್ತು, ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಸುಖ, ಉತ್ತಮ ಆಹಾರ, ಅದೃಷ್ಟ ಮತ್ತು ಆದಾಯ", "wealth, children, spouse, comforts, good food, good fortune and income", E, E),
  3: ("ಸುಖ, ಸಂಪತ್ತು, ಮನೋದೃಢತೆ, ಸಹೋದರರ ಬೆಂಬಲ, ಕೃಷಿ, ವಸ್ತ್ರ ಮತ್ತು ಆಭರಣ", "comfort, wealth, firmness of mind, brothers' support, agriculture, clothes and ornaments", E, E),
  4: ("ಸುಖ, ವಾಹನ, ಭೂಮಿ, ಕೃಷಿ, ಸಂಪತ್ತು, ಮನೆಯ ಕಾರ್ಯ ಮತ್ತು ಕೀರ್ತಿ", "comfort, vehicles, land, agriculture, wealth, household affairs and fame", "ತಾಯಿಯ ಆರೋಗ್ಯ ಮತ್ತು ಯೋಗಕ್ಷೇಮ", "the mother's health and wellbeing"),
  5: ("ಸುಖ, ಸಂಗಾತಿ, ಸಂಪತ್ತು, ಮಕ್ಕಳು ಮತ್ತು ಸ್ನೇಹಿತರ ಬೆಂಬಲ", "comfort, spouse, wealth, children and friends' support", E, E),
  6: (E, E, "ತೊಂದರೆ, ಜಗಳ, ಬೇಕಾದ ವಸ್ತುಗಳಿಂದ ದೂರ, ಕಳ್ಳತನ, ಅಗ್ನಿ, ನೀರಿನ ತೊಂದರೆ, ಮೂತ್ರ ಮತ್ತು ಧನ ನಷ್ಟ", "troubles, quarrels, separation from desired things, theft, fire, trouble with water, urinary health and loss of wealth"),
  7: ("ಸಂಗಾತಿ, ಮಕ್ಕಳು, ಸುಖ, ಒಳ್ಳೆಯ ನಿದ್ರೆ ಮತ್ತು ವಸ್ತ್ರ", "spouse, children, comfort, good sleep and clothes", "ಮಾನಸಿಕ ಒತ್ತಡ, ದೇಹ ದೌರ್ಬಲ್ಯ ಮತ್ತು ಮೂತ್ರ ಸಮಸ್ಯೆ", "mental strain, bodily weakness and urinary health"),
  8: (E, E, "ದೇಹ ದೌರ್ಬಲ್ಯ, ನೀರಿನ ಬಳಿ ಎಚ್ಚರ, ವಿದೇಶ ಪ್ರಯಾಣ ಮತ್ತು ತಾಯಿಯ ಯೋಗಕ್ಷೇಮ", "bodily weakness, caution near water, foreign travel and the mother's wellbeing"),
  9: ("ತಂದೆಯ ಸಹಾಯ, ಧಾರ್ಮಿಕ ಆಚರಣೆ, ವಿವಾಹ ಮತ್ತು ಅಧಿಕಾರ", "the father's help, religious observance, marriage and authority", E, E),
  10: ("ಕೀರ್ತಿ, ವಿದ್ಯೆ, ಸಾರ್ವಜನಿಕ ಹಿತದ ಕಾರ್ಯ, ಸುಖ, ಭೂಮಿ, ಮಕ್ಕಳು, ವಾಹನ ಮತ್ತು ಬಂಧುಗಳ ಗೌರವ", "fame, learning, acts of public good, comfort, land, children, vehicles and the respect of relatives and friends", E, E),
  11: ("ವಿವಿಧ ಆದಾಯ, ಉತ್ತಮ ಆಹಾರ, ವಸ್ತ್ರ, ವಿನೋದ, ಸಂಗಾತಿ, ಮಕ್ಕಳು ಮತ್ತು ಮನಸ್ಸಿನ ಸುಖ", "income of many kinds, good food, clothes, recreation, spouse, children and peace of mind", E, E),
  12: (E, E, "ಉದ್ಯೋಗದ ಸ್ಥಿರತೆ, ಆಡಳಿತದಿಂದ ಸುಳ್ಳು ಆರೋಪ, ಧನ-ಅದೃಷ್ಟ-ಸ್ಥಾನ ನಷ್ಟ ಮತ್ತು ದುಃಖ", "job security, false blame from authority, loss of wealth, luck and position, and sorrow"),
 },
 "Mars": {
  2: ("ಕುಟುಂಬದ ಕಡೆ ಗಮನ, ಸಂಪತ್ತು ಮತ್ತು ಆಡಳಿತದ ವಿಷಯಗಳಲ್ಲಿ ಆಸಕ್ತಿ", "attention to family and wealth and to matters of administration", "ಮುಖದ ಆರೋಗ್ಯ ಮತ್ತು ಧನ ವಿಷಯ", "the face and money matters"),
  3: ("ಸುಖ, ಶತ್ರುಗಳ ಮೇಲೆ ಜಯ, ತಾಳ್ಮೆ, ಸಂಪತ್ತು, ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಸಹೋದರರು ಮತ್ತು ಆಡಳಿತದಿಂದ ಗೌರವ", "happiness, victory over opponents, patience, wealth, children, spouse, brothers and honour from authority", E, E),
  4: (E, E, "ವಾಸಸ್ಥಳ ಬದಲಾವಣೆ, ಬಂಧುಗಳ ವಿರೋಧ, ಆಡಳಿತದ ತೊಂದರೆ, ಕಳ್ಳತನ, ಅಗ್ನಿ ಮತ್ತು ಕಠಿಣ ಕಾರ್ಯಗಳು", "a change of residence, opposition from relatives, trouble with authority, theft, fire and hard tasks"),
  5: ("ಕೀರ್ತಿ ಮತ್ತು ವಿವೇಚನಾ ಶಕ್ತಿ", "fame and the power of discrimination", "ಕಣ್ಣು, ಧನ ನಷ್ಟ ಮತ್ತು ಮನಸ್ತಾಪ", "the eyes, loss of wealth and rifts"),
  6: (E, E, "ತೊಂದರೆ, ಕಳ್ಳತನ, ಅಗ್ನಿ, ಆಡಳಿತದ ಒತ್ತಡ, ಹುಣ್ಣು, ಕ್ಷಯ ಮತ್ತು ಮೂತ್ರ ಸಮಸ್ಯೆ", "trouble, theft, fire, pressure from authority, boils, wasting illness and urinary health"),
  7: (E, E, "ಸಂಗಾತಿಯ ವಿಷಯ, ಗುದ ಮತ್ತು ಮೂತ್ರ ಮಾರ್ಗದ ಆರೋಗ್ಯ", "the spouse, and anal and urinary health"),
  8: (E, E, "ದುಃಖ, ಭಯ, ಚರ್ಮದ ಹುಣ್ಣು, ಆಹಾರದ ಅರುಚಿ, ಆಸ್ತಿ ನಷ್ಟ ಮತ್ತು ವಿದೇಶ ಪ್ರಯಾಣ", "sorrow, fear, skin eruptions, distaste for food, loss of property and foreign travel"),
  9: (E, E, "ವೃತ್ತಿಯಲ್ಲಿ ಹಿನ್ನಡೆ, ಗುರು-ಹಿರಿಯರ ಯೋಗಕ್ಷೇಮ, ತಪಸ್ಸಿನಲ್ಲಿ ಅಡೆತಡೆ ಮತ್ತು ಭಯ", "a setback in career, the wellbeing of teachers and elders, obstacles in austerities and fear"),
  10: (E, E, "ಒಳ್ಳೆಯ ಕಾರ್ಯಗಳಿಗೆ ಅಡೆತಡೆ, ನಿರಾಶೆ, ಅಪಕೀರ್ತಿ, ವಿದ್ಯೆ-ಸಂಪತ್ತಿನ ನಷ್ಟ", "obstacles to good work, frustration, bad name, and loss of learning and wealth"),
  11: ("ಅಧಿಕಾರ, ಸಂಪತ್ತು, ಆಡಳಿತದಿಂದ ಗೌರವ, ವಿಜಯ, ಪರಾಕ್ರಮ, ಮಾತಿನ ಬೆಂಬಲ ಮತ್ತು ಮನೋಬಲ", "authority, wealth, honour from those in power, victory, prowess, support through speech and strength of mind", E, E),
  12: (E, E, "ಹಣಕಾಸಿನ ನಷ್ಟ, ಆಡಳಿತದ ಭಯ, ಆಸ್ತಿ ನಷ್ಟ, ಸಹೋದರರು ಮತ್ತು ದೂರದ ವಾಸ", "financial loss, fear of authority, loss of property, brothers and living in another land"),
 },
 "Mercury": {
  1: ("ಆಡಳಿತದಿಂದ ಗೌರವ, ಕೃಷಿ ಆದಾಯ, ಅದೃಷ್ಟ ಮತ್ತು ವಾಹನ", "honour from authority, income from agriculture, luck and vehicles", E, E),
  2: ("ವಿದ್ಯೆ, ಕೀರ್ತಿ, ಆಡಳಿತದಿಂದ ಗೌರವ ಮತ್ತು ಪ್ರಾಮುಖ್ಯ", "learning, fame, honour and prominence under authority", E, E),
  3: ("ಸಂಗೀತದಲ್ಲಿ ಆಸಕ್ತಿ ಮತ್ತು ಗೌರವ", "interest in music and honour", "ಮನಸ್ಸಿನ ಗೊಂದಲ, ಕರುಳು ಮತ್ತು ಆಹಾರದ ತೊಂದರೆ", "a confused mind, and trouble with the intestines and food"),
  4: (E, E, "ಮನೆ, ಧಾನ್ಯ, ಸುಖ ಮತ್ತು ಸ್ಥಾನದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ; ಪ್ರಯತ್ನಗಳಲ್ಲಿ ಅಡೆತಡೆ", "home, grain, comfort and position; obstacles in efforts"),
  5: (E, E, "ಕಠಿಣ ಮನೋಭಾವ, ಕಷ್ಟ, ಕೆಳ ಹುದ್ದೆ ಮತ್ತು ಕಷ್ಟದಿಂದ ಧನ ಪ್ರಾಪ್ತಿ", "a harsh mindset, hardship, a lowly post and money that comes with difficulty"),
  6: (E, E, "ಚರ್ಮ, ವಾಂತಿ ಮತ್ತು ಕಾಮಾಲೆ; ಅಗ್ನಿ, ಆಡಳಿತ ಮತ್ತು ಕಳ್ಳರಿಂದ ರಕ್ಷಣೆ", "skin, vomiting and jaundice; protection against fire, authority and thieves"),
  7: ("ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಸಂಪತ್ತು, ವಿದ್ಯೆ, ವಿನೋದ, ವಸ್ತ್ರ, ಬಿರುದು ಮತ್ತು ಆಡಳಿತದೊಂದಿಗೆ ಸ್ನೇಹ", "children, spouse, wealth, learning, recreation, clothes, honours and friendship with authority", E, E),
  8: (E, E, "ಚರ್ಮ, ವಾಂತಿ ಮತ್ತು ಕಾಮಾಲೆ; ಅಗ್ನಿ, ಆಡಳಿತ ಮತ್ತು ಕಳ್ಳರಿಂದ ರಕ್ಷಣೆ", "skin, vomiting and jaundice; protection against fire, authority and thieves"),
  9: ("ಅಭ್ಯುದಯ, ಸಂಗಾತಿ, ಮಕ್ಕಳು, ಸಂಪತ್ತು, ತೀರ್ಥ ಸ್ನಾನ, ಜಪ, ಹೋಮ ಮತ್ತು ದಾನ", "progress in life, spouse, children, wealth, sacred baths, japa, homa and charity", E, E),
  10: ("ರಾಜನ ಸಮಾನ ಸ್ಥಾನ, ಸುಖ, ಸಂಪತ್ತು, ಬರವಣಿಗೆ, ಕಾವ್ಯ, ಸಾರ್ವಜನಿಕ ಕೀರ್ತಿ ಮತ್ತು ಧಾರ್ಮಿಕ ಕಾರ್ಯ", "status like a ruler's, comfort, wealth, writing, poetry, public name and religious work", E, E),
  11: ("ಹಲವು ಮೂಲಗಳಿಂದ ಸಂಪತ್ತು: ಕೃಷಿ, ವ್ಯಾಪಾರ, ಬುದ್ಧಿ ಕಾರ್ಯ, ಗೌರವ ಮತ್ತು ದಾನ", "wealth from many sources: agriculture, trade, intellectual work, honours and gifts", E, E),
  12: (E, E, "ಅನಿರೀಕ್ಷಿತ ಅಪಾಯ, ದೈಹಿಕ ಗಾಯ, ಸಂಗಾತಿ-ಬಂಧುಗಳೊಂದಿಗೆ ಜಗಳ ಮತ್ತು ಆಡಳಿತದ ಅಸಮಾಧಾನ", "sudden dangers, bodily injury, clashes with spouse and relatives and displeasure of authority"),
 },
 "Jupiter": {
  2: ("ಸಂಪತ್ತು, ಆಡಳಿತದಿಂದ ಗೌರವ, ವಿದ್ವತ್ ಸಭೆಗಳಲ್ಲಿ ಭಾಗವಹಿಸುವಿಕೆ, ವಿಜಯ ಮತ್ತು ಸುಖ", "wealth, honour from authority, taking part in learned debates, victory and happiness", E, E),
  3: ("ಆಡಳಿತದಿಂದ ಗೌರವ, ಸಹೋದರರಿಂದ ಭೂಮಿ, ಆಹಾರ, ವಸ್ತ್ರ, ಆಭರಣ, ವಿವೇಕ ಮತ್ತು ಧೈರ್ಯ", "honour from authority, land from brothers, food, clothes, ornaments, wisdom and bravery", E, E),
  4: ("ವಾಹನ, ಆಡಳಿತದೊಂದಿಗೆ ಸ್ನೇಹ ಮತ್ತು ಅಧಿಕಾರ ಅಥವಾ ಅದಕ್ಕೆ ಸಮಾನ ಸ್ಥಾನ", "vehicles, friendship with authority and power, or a standing close to it", E, E),
  5: ("ಮಂತ್ರ ಜಪ, ಸುಖ, ಮಕ್ಕಳು, ಆಡಳಿತದಿಂದ ಗೌರವ ಮತ್ತು ವೇದಾಂತ ಶ್ರವಣ", "mantra worship, happiness, children, honour from authority and hearing Vedanta", E, E),
  6: ("ಆರಂಭದಲ್ಲಿ ಉತ್ತಮ ಆರೋಗ್ಯ, ಮಕ್ಕಳು ಮತ್ತು ಸಂಗಾತಿಯ ಲಾಭ", "good health, children and gains through the spouse in the first part", "ನಂತರದ ಭಾಗದಲ್ಲಿ ಸಂಗಾತಿ, ಧನ, ಕಳ್ಳತನ ಮತ್ತು ಆರೋಗ್ಯದ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "spouse, wealth, theft and health in the later part"),
  7: ("ಸಂಗಾತಿ, ಸಂಪತ್ತು, ಮಕ್ಕಳು, ಸುಖ, ವಿದೇಶ ಪ್ರಯಾಣ, ವಿಜಯ, ಸದಾಚಾರ ಮತ್ತು ಧ್ಯಾನ", "spouse, wealth, children, happiness, travel abroad, victory, virtue and meditation", E, E),
  8: ("ದೂರದ ಸ್ಥಳದಲ್ಲಿ ಸಂಗಾತಿ, ಮಕ್ಕಳು ಮತ್ತು ಗೌರವ; ಸುಖ", "comfort, and in a faraway place a spouse, children and honour", "ಬಂಧುಗಳ ವಿಷಯ ಮತ್ತು ಸ್ಥಾನದ ಬದಲಾವಣೆ", "relatives and a change of position"),
  9: ("ಸಂಪತ್ತು, ವಿದ್ಯೆ, ವಿಜಯ, ಸುಖ, ಸಂಗಾತಿ, ಮಕ್ಕಳು, ಆಡಳಿತದ ಕೃಪೆ, ಸೇವಾ ಕಾರ್ಯ ಮತ್ತು ಜನಪ್ರಿಯತೆ", "wealth, learning, victory, comfort, spouse, children, favour from authority, service to others and popularity", E, E),
  10: ("ಅಧಿಕಾರ (ರಾಜಯೋಗ ಇದ್ದರೆ), ಸಂಪತ್ತು, ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಪುಣ್ಯ ಕಾರ್ಯ ಮತ್ತು ಒಳ್ಳೆಯ ಅಧಿಕಾರಿಗಳ ಸಂಪರ್ಕ", "authority (when there is a raja yoga), otherwise wealth, children, spouse, virtuous deeds and contact with good leaders", E, E),
  11: ("ಅಧಿಕಾರ, ಹೆಚ್ಚಿನ ಸಂಪತ್ತು, ಸಂಗಾತಿ ಮತ್ತು ಮಕ್ಕಳು", "authority, much wealth, spouse and children", "ಆಡಳಿತದ ವಿರೋಧ ಮತ್ತು ಬಂಧುಗಳ ಅಸಮಾಧಾನ", "opposition from authority and resentment of relatives"),
  12: ("ವಾಹನ ಮತ್ತು ದೂರ ದೇಶ ಪ್ರಯಾಣ", "vehicles and travel to far lands", E, E),
 },
 "Venus": {
  1: ("ಆಡಳಿತದಿಂದ ಗೌರವ, ಆಭರಣ, ಜಾನುವಾರು, ಸಂಪತ್ತು, ಕೃಷಿ ಮತ್ತು ಹೆಚ್ಚಿನ ಉತ್ಸಾಹ", "honour from authority, jewels, cattle, wealth, agriculture and great zeal", "ಇತರರ ಟೀಕೆ-ಮಾತು", "gossip and criticism by others"),
  2: ("ಧಾನ್ಯ, ಮಧುರ ಮಾತು, ಇತರರಿಗೆ ಒಳ್ಳೆಯದು ಮಾಡುವುದು ಮತ್ತು ಗೌರವ", "grain, pleasant speech, doing good to others and honour", "ಧನ ಲಾಭ ಮತ್ತು ನಷ್ಟ ಎರಡೂ ಇರುವ ಸಾಧ್ಯತೆ", "wealth that comes and goes"),
  3: ("ತಾಳ್ಮೆ, ಉತ್ಸಾಹ, ಅಜೇಯ ಶಕ್ತಿ, ಉತ್ತಮ ವಸ್ತ್ರ, ಆಭರಣ, ವಾಹನ ಮತ್ತು ಸಹೋದರರ ಅಭಿವೃದ್ಧಿ", "patience, zeal, great drive, fine clothes, ornaments, vehicles and progress for brothers", E, E),
  4: ("ಅಧಿಕಾರ, ಸುಖ, ಗೌರವ, ಕೃಷಿ, ಸಂಪತ್ತು, ಜಾನುವಾರು ಮತ್ತು ಕೀರ್ತಿ", "authority, much happiness, honour, agriculture, wealth, cattle and fame", E, E),
  5: ("ಮಕ್ಕಳು, ಕೀರ್ತಿ, ಆಡಳಿತದಿಂದ ಗೌರವ ಮತ್ತು ಎಲ್ಲರ ಹಿತ ಕಾರ್ಯ", "children, fame, honour from authority and work for the welfare of all", E, E),
  7: (E, E, "ಸಂಗಾತಿಯಿಂದ ದೂರ ಅಥವಾ ವಿದೇಶ, ಆರೋಗ್ಯ ಮತ್ತು ಧನ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "separation or travel abroad for the spouse, and health and money"),
  8: ("ಸ್ವಲ್ಪ ಸುಖ ಮತ್ತು ಸ್ವಲ್ಪ ಸಂಪತ್ತು", "a little comfort and some wealth", "ಆಯುಧ, ಅಗ್ನಿ ಮತ್ತು ಕಳ್ಳತನದಿಂದ ರಕ್ಷಣೆ; ಸ್ನೇಹಿತರಿಂದ ಅಡೆತಡೆ", "protection against weapons, fire and theft; obstacles from friends"),
  9: ("ಆಡಳಿತದಿಂದ ಗೌರವ, ಧಾರ್ಮಿಕ ಕಾರ್ಯ ಮತ್ತು ಗುರುಗಳಿಗೆ ಸುಖ-ಕೀರ್ತಿ", "honour from authority, religious work and happiness and fame for the teacher", E, E),
  10: ("ವಿದ್ಯೆ, ಸಂಪತ್ತು, ಆಡಳಿತದಿಂದ ಗೌರವ, ಪ್ರಗತಿ, ಆಕರ್ಷಣೆ, ಪರಾಕ್ರಮ ಮತ್ತು ಕೀರ್ತಿ", "learning, wealth, honour from authority, progress, personal charm, prowess and fame", E, E),
  11: ("ಸುಗಂಧ, ಹೂವು, ವಸ್ತ್ರ, ಗೌರವ, ಮಕ್ಕಳ ಸುಖ, ಸಂಪತ್ತು, ಕೃಷಿ, ವ್ಯಾಪಾರ, ದಾನ ಮತ್ತು ಬರವಣಿಗೆಯಿಂದ ಹೆಸರು", "scents, flowers, clothes, honour, happiness from children, wealth, agriculture, trade, charity and a name through writing", E, E),
  12: ("ಧಾನ್ಯ, ಸಂಪತ್ತು ಮತ್ತು ಆಡಳಿತದಿಂದ ಗೌರವ", "grain, wealth and honour from authority", "ಸ್ಥಾನದ ಬದಲಾವಣೆ, ದೂರದ ವಾಸ ಮತ್ತು ತಾಯಿಯಿಂದ ದೂರ", "a change of position, living away and distance from the mother"),
 },
 "Saturn": {
  1: (E, E, "ದೇಹ ದೌರ್ಬಲ್ಯ, ಸ್ಥಾನ ಬದಲಾವಣೆ, ಮನೆಯಿಂದ ದೂರ ವಾಸ, ಆಡಳಿತದ ಅಸಮಾಧಾನ ಮತ್ತು ತಲೆನೋವು", "bodily weakness, a change of position, living away from home, displeasure of authority and headaches"),
  2: (E, E, "ಧನ ನಷ್ಟ, ಕಣ್ಣಿನ ತೊಂದರೆ, ಆಡಳಿತದ ಅಸಮಾಧಾನ, ಮನಸ್ಸಿನ ಪಶ್ಚಾತ್ತಾಪ ಮತ್ತು ಆಹಾರದ ಅರುಚಿ", "loss of wealth, eye trouble, displeasure of authority, remorse and distaste for food"),
  3: ("ಕೃಷಿ, ಹಸು ಮತ್ತು ಸಂಪತ್ತಿನಿಂದ ಆದಾಯ", "income from agriculture, cattle and wealth", "ಮನಸ್ಸಿನ ಗೊಂದಲ, ಉತ್ಸಾಹ ಕುಂದುವುದು ಮತ್ತು ಸಹೋದರರೊಂದಿಗೆ ಬಿರುಕು", "a confused mind, flagging zeal and strain with brothers"),
  4: (E, E, "ತಾಯಿಯ ಯೋಗಕ್ಷೇಮ, ಮನೆಯ ಅಗ್ನಿ ಸುರಕ್ಷತೆ, ಸ್ಥಾನ ಬದಲಾವಣೆ ಮತ್ತು ಕಳ್ಳತನದಿಂದ ರಕ್ಷಣೆ", "the mother's wellbeing, fire safety at home, a change of position and protection against theft"),
  5: (E, E, "ಮಕ್ಕಳು, ಮಾನಸಿಕ ಆರೋಗ್ಯ, ಆಡಳಿತದ ಅಸಮಾಧಾನ, ಸೇವಕರು ಮತ್ತು ಧನದ ವಿಷಯ", "children, mental health, displeasure of authority, servants and money"),
  6: (E, E, "ಶತ್ರುಗಳು, ರೋಗ, ಕಳ್ಳತನ, ವಿಷ ಮತ್ತು ಭೂಮಿ-ಮನೆಯ ವಿಷಯ", "opponents, illness, theft, poison and land and house matters"),
  7: (E, E, "ಶತ್ರುಗಳು, ಮೂತ್ರ ಸಮಸ್ಯೆ ಮತ್ತು ಸಂಗಾತಿಯೊಂದಿಗೆ ಮನಸ್ತಾಪ", "opponents, urinary health and strain with the spouse"),
  8: (E, E, "ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಸಂಪತ್ತು, ಸೇವಕರು, ಜಾನುವಾರು ಮತ್ತು ಭೂಮಿಯ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "children, spouse, wealth, servants, cattle and land"),
  9: (E, E, "ತಂದೆ-ಗುರುಗಳ ಯೋಗಕ್ಷೇಮ, ವಿದೇಶ ಪ್ರಯಾಣ ಮತ್ತು ಕುಟುಂಬದ ವಿಷಯ", "the wellbeing of father and teacher, foreign travel and family matters"),
  10: (E, E, "ಕಾರ್ಯದಲ್ಲಿ ಅಡೆತಡೆ, ವಿದೇಶ ಪ್ರಯಾಣ, ಸ್ಥಾನ ನಷ್ಟ ಮತ್ತು ಆಡಳಿತ-ಕಾನೂನಿನ ತೊಂದರೆ", "frustration in work, foreign travel, loss of position and trouble with authority or the law"),
  11: ("ವಿವಿಧ ರೀತಿಯ ಸಂಪತ್ತು, ಸುಖ, ಗೌರವ, ಮಕ್ಕಳು, ಸಂಗಾತಿ, ಸೇವಕರು, ಮನಶ್ಶಾಂತಿ ಮತ್ತು ಕೃಷಿ ಲಾಭ", "wealth of many kinds, comfort, honour, children, spouse, servants, peace of mind and gain from agriculture", E, E),
  12: (E, E, "ಕಳ್ಳತನ, ಅಗ್ನಿ, ಆಡಳಿತದ ತೊಂದರೆ, ದುಃಖ, ವಿದೇಶ ಪ್ರಯಾಣ ಮತ್ತು ಬಂಧುಗಳ ವಿಷಯ", "theft, fire, trouble with authority, sorrow, foreign travel and relatives"),
 },
 "Rahu": {
  1: (E, E, "ವಿವೇಚನೆ, ದುಃಖ, ವಿಷ-ಅಗ್ನಿ-ಆಯುಧಗಳ ಬಳಿ ಎಚ್ಚರ ಮತ್ತು ಸೋಲಿನ ಭಯ", "discernment, sorrow, care around poison, fire and weapons, and fear of defeat"),
  2: (E, E, "ಅಧಿಕಾರ ಮತ್ತು ಧನ ನಷ್ಟ, ಆಹಾರ, ಸೇವೆ, ಕೋಪ ಮತ್ತು ಸುಳ್ಳು ಹೇಳುವ ಪ್ರವೃತ್ತಿ", "loss of power and wealth, food, service, anger and a tendency to untruth"),
  3: ("ಮಕ್ಕಳು, ಸಂಪತ್ತು, ಸಂಗಾತಿ, ಸಹೋದರರು, ಕೃಷಿ, ಪ್ರಗತಿ, ಅಧಿಕಾರ, ವಿದೇಶ ಪ್ರಯಾಣ ಮತ್ತು ಆಡಳಿತದಿಂದ ಗೌರವ", "happiness from children, wealth, spouse, brothers and agriculture, progress, power, foreign travel and honour from authority", E, E),
  4: (E, E, "ತಾಯಿಯ ಯೋಗಕ್ಷೇಮ, ಭೂಮಿ-ಧನ ನಷ್ಟ, ಆಡಳಿತದ ಅಸಮಾಧಾನ, ಕಳ್ಳತನ, ಅಗ್ನಿ ಮತ್ತು ಕುಟುಂಬದ ಆರೋಗ್ಯ", "the mother's wellbeing, loss of land and wealth, displeasure of authority, theft, fire and family health"),
  5: (E, E, "ಬುದ್ಧಿ ಗೊಂದಲ, ಆಹಾರದ ಅರುಚಿ, ಬೌದ್ಧಿಕ ವಾದ, ಆಡಳಿತದ ಅಸಮಾಧಾನ ಮತ್ತು ಮಕ್ಕಳ ವಿಷಯ", "mental confusion, loss of taste for food, intellectual quarrels, displeasure of authority and children"),
  6: (E, E, "ನಷ್ಟ, ಕಳ್ಳತನ, ಅಗ್ನಿ, ಆಡಳಿತದ ಭಯ, ಹೊಟ್ಟೆ ನೋವು, ಪಿತ್ತ ಮತ್ತು ಚರ್ಮದ ತೊಂದರೆ", "losses, theft, fire, fear of authority, colic, bilious troubles and skin problems"),
  8: (E, E, "ಮಕ್ಕಳು, ಸಂಪತ್ತು, ಕಳ್ಳತನ, ಅಗ್ನಿ, ಆಡಳಿತ, ಸ್ವಂತ ಜನರು, ಕಾಡು ಪ್ರಾಣಿಗಳ ಬಳಿ ಎಚ್ಚರ ಮತ್ತು ದುಃಖ", "children, wealth, theft, fire, authority, one's own people, caution near wild animals, and sorrow"),
  9: (E, E, "ತಂದೆ, ಗುರು, ಸಹೋದರರು, ಮಕ್ಕಳು, ಸಂಪತ್ತು ಮತ್ತು ದೂರ ಪ್ರಯಾಣ", "father, teacher, brothers, children, wealth and distant travel"),
  10: ("ಒಳ್ಳೆಯ ಕರ್ಮ, ಪುರಾಣ ಶ್ರವಣ ಮತ್ತು ಪುಣ್ಯ ಸ್ನಾನ", "good deeds, hearing the Puranas and sacred baths", "ಪಾಪಗ್ರಹ ಸಂಗ ಇದ್ದರೆ ಜನರ ಟೀಕೆ, ಮಕ್ಕಳು, ಸಂಗಾತಿ ಮತ್ತು ಅಗ್ನಿಯ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "public criticism, children, spouse and fire if a malefic joins"),
  11: ("ಆಡಳಿತದಿಂದ ಗೌರವ, ಸಂಪತ್ತು, ಸಂಗಾತಿ, ಭೂಮಿ, ಮನೆ ಮತ್ತು ಆಸ್ತಿ", "honour from authority, wealth, spouse, land, houses and property", E, E),
  12: (E, E, "ವಾಸಸ್ಥಳ ಬದಲಾವಣೆ, ಮಾನಸಿಕ ತೊಂದರೆ, ಸಂಗಾತಿ-ಮಕ್ಕಳಿಂದ ದೂರ, ಕೃಷಿ, ಜಾನುವಾರು ಮತ್ತು ಧನ ನಷ್ಟ", "leaving one's country, mental trouble, separation from spouse and children, and loss of agriculture, cattle and wealth"),
 },
 "Ketu": {
  1: (E, E, "ಜ್ವರ, ಉದರ ಬಾಧೆ, ಚರ್ಮದ ಹುಣ್ಣು ಮತ್ತು ಸೋಂಕು ರೋಗಗಳ ವಿಷಯದಲ್ಲಿ ಎಚ್ಚರ", "fever, stomach upsets, boils and infections"),
  2: (E, E, "ಧನ ನಷ್ಟ, ಕಠಿಣ ಮಾತು, ಮನಸ್ಸಿನ ದುಃಖ ಮತ್ತು ಆಹಾರ", "loss of wealth, curt speech, mental sorrow and food"),
  3: ("ಸುಖ", "much happiness", "ಮನಸ್ಸಿನ ಕಳವಳ ಮತ್ತು ಸಹೋದರರ ಬಗ್ಗೆ ತಣ್ಣನೆಯ ಭಾವ", "mental unease and a cooling towards brothers"),
  4: ("ಮನೆಯಲ್ಲಿ ಧಾನ್ಯ ಸುಖ", "grain and sufficiency at home", "ಸುಖ ಕಡಿಮೆ; ಸಂಗಾತಿ-ಮಕ್ಕಳ ವಿಷಯ", "less comfort, and matters of spouse and children"),
  5: (E, E, "ಮಕ್ಕಳು, ಬುದ್ಧಿ ಗೊಂದಲ, ಆಡಳಿತದ ಅಸಮಾಧಾನ ಮತ್ತು ಧನ ನಷ್ಟ", "children, mental confusion, displeasure of authority and loss of wealth"),
  6: (E, E, "ಕಳ್ಳತನ, ವಿಷ ಮತ್ತು ಅಗ್ನಿಯಿಂದ ರಕ್ಷಣೆ; ಸರಳ ಜೀವನ", "protection against theft, poison and fire; a simple way of living"),
  8: (E, E, "ದುಃಖ, ತಂದೆಯ ಯೋಗಕ್ಷೇಮ, ಕೆಮ್ಮು, ಉಬ್ಬಸ ಮತ್ತು ಕರುಳಿನ ತೊಂದರೆ", "sorrow, the father's wellbeing, cough, asthma and bowel trouble"),
  9: (E, E, "ತಂದೆ ಅಥವಾ ಗುರುವಿನ ಯೋಗಕ್ಷೇಮ ಮತ್ತು ಪುಣ್ಯ ಕಾರ್ಯಗಳಲ್ಲಿ ಹಿನ್ನಡೆ", "the wellbeing of father or teacher, and a setback in meritorious acts"),
  10: ("ಸುಖ", "happiness", "ಗೌರವ ಕುಂದುವುದು, ಮನಸ್ಸಿನ ಗೊಂದಲ ಮತ್ತು ಮಾನಸಿಕ ಆರೋಗ್ಯ", "loss of honour, a confused mind and mental health"),
  11: ("ಸುಖ, ಸಹೋದರರ ಸಂತೋಷ, ದಾನ ಮತ್ತು ಯಜ್ಞ ಕಾರ್ಯ", "comfort, the happiness of brothers, charity and sacrificial rites", E, E),
  12: (E, E, "ಕಷ್ಟ, ಸ್ಥಾನ ನಷ್ಟ, ದೂರದ ವಾಸ, ಆಡಳಿತದ ತೊಂದರೆ ಮತ್ತು ಕಣ್ಣಿನ ಆರೋಗ್ಯ", "hardship, loss of position, living abroad, trouble with authority and the eyes"),
 },
}
LAGNA_NOTE = {}


def entries(p, lons, lagna, lang="en"):
    """[(tone, text)] for the planet's house; two entries when both a good and a care line exist."""
    row = H.get(p, {}).get((int(lons[p] // 30) % 12 - lagna) % 12 + 1)
    if not row:
        return []
    house = (int(lons[p] // 30) % 12 - lagna) % 12 + 1
    kn = lang == "kn"
    gk, ge, ck, ce = row
    out = []
    if (gk if kn else ge):
        out.append(("good", (f"{PKN[p]} {house}ನೇ ಭಾವದಲ್ಲಿ: ದಶಾ ಕಾಲದಲ್ಲಿ {gk} ಸಾಧ್ಯತೆ." if kn else f"{p} in the {house}{_o(house)} house: in its period, a tendency towards {ge}.")))
    if (ck if kn else ce):
        out.append(("care", (f"{PKN[p]} {house}ನೇ ಭಾವದಲ್ಲಿ: {ck}" + ("." if ck.endswith("ಎಚ್ಚರ") else " — ಎಚ್ಚರ.") if kn else f"{p} in the {house}{_o(house)} house: an area needing care: {ce}.")))
    return out


def _o(n):
    return "th" if 10 < n % 100 < 14 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
