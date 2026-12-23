# Accuracy and testing

The app follows the **Ontikoppal panchanga convention** (Surya Siddhanta model) for dates near the 2025-26 panchanga, and exact modern (Drik) positions for other dates. The two systems can differ by a tithi near its boundary, which moves some festival dates by a day.

## What is tested (`python -m pytest tests`)
- **Festival dates** for Ugadi, Maha Shivaratri, Rama Navami, Akshaya Tritiya, Narasimha Jayanti, Guru Purnima, Ganesha Chaturthi, Mahalaya, Navaratri, Vijayadashami, Karthika Purnima and Deepavali, against published panchanga dates (Bengaluru).
- **Once per year:** Ugadi, Navaratri, Mahalaya, Narasimha Jayanti and Akshaya Tritiya must appear exactly once in each year from 2024 to 2030, never missing or duplicated.
- **Ephemeris:** Lahiri ayanamsa at J2000, and sunrise and sunset for Bengaluru.
- **Panchang consistency:** sunrise before sunset, tithi end times in order.
- **Kundali Milan:** the total of the Ashtakoota table stays within 0 to 36.

## Festival rules
Rules follow Dharma Sindhu: Pratipada in daytime when no sunrise holds it (Ugadi, Navaratri), Chaturdashi at sunset (Narasimha Jayanti), Tritiya in the forenoon (Akshaya Tritiya), Aparahna for Mahalaya Amavasya and Vijayadashami.

## Bugs found and fixed through checking
- Mahalaya Amavasya fell on the wrong day in some years (aparahna rule added).
- Ugadi was missing in 2026 because no sunrise holds Pratipada that year.
- Narasimha Jayanti used the sunrise tithi instead of the sunset tithi.

## Known limits
- Ontikoppal and Drik differ on a few Ekadashi, Pradosha and festival dates. The app keeps the Ontikoppal result.
- Readings (Jataka, Prashna) are tendencies drawn from classical texts. No method gives reliable event timing, and the app does not claim it.
