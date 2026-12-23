"""Festival dates (Bengaluru, Ontikoppal convention) checked against published panchanga dates."""
import cal
import pytest

BLR = (12.97, 77.59, "Asia/Kolkata")


def festival_dates(year, fragment):
    out = []
    for m in range(1, 13):
        r = cal.month_calendar(year, m, *BLR, "en", "ontikoppal")
        for d in (r["days"] if isinstance(r, dict) else r):
            for t in d.get("tags", d.get("festivals", [])):
                n = t["name"] if isinstance(t, dict) else t
                if fragment.lower() in n.lower():
                    out.append(d["date"])
    return out


GOLDEN = [
    ("Ugadi", 2024, "2024-04-09"), ("Ugadi", 2025, "2025-03-30"), ("Ugadi", 2026, "2026-03-19"),
    ("Ugadi", 2027, "2027-04-07"), ("Ugadi", 2028, "2028-03-27"),
    ("Maha Shivaratri", 2025, "2025-02-26"), ("Maha Shivaratri", 2026, "2026-02-15"),
    ("Rama Navami", 2025, "2025-04-06"),
    ("Akshaya Tritiya", 2025, "2025-04-30"), ("Akshaya Tritiya", 2026, "2026-04-20"),
    ("Narasimha Jayanti", 2024, "2024-05-21"), ("Narasimha Jayanti", 2025, "2025-05-11"),
    ("Guru Purnima", 2025, "2025-07-10"), ("Guru Purnima", 2026, "2026-07-29"),
    ("Ganesha Chaturthi", 2025, "2025-08-27"), ("Ganesha Chaturthi", 2026, "2026-09-14"),
    ("Mahalaya Amavasya", 2025, "2025-09-21"), ("Mahalaya Amavasya", 2026, "2026-10-10"),
    ("Navaratri begins", 2025, "2025-09-22"), ("Navaratri begins", 2026, "2026-10-11"),
    ("Vijayadashami", 2025, "2025-10-02"), ("Vijayadashami", 2026, "2026-10-20"),
    ("Karthika Purnima", 2025, "2025-11-05"),
    ("Deepavali Amavasya", 2026, "2026-11-08"),
]


@pytest.mark.parametrize("name,year,expected", GOLDEN)
def test_golden_dates(name, year, expected):
    assert expected in festival_dates(year, name)


@pytest.mark.parametrize("year", range(2024, 2031))
@pytest.mark.parametrize("name", ["Ugadi", "Navaratri begins", "Mahalaya Amavasya", "Narasimha Jayanti", "Akshaya Tritiya"])
def test_exactly_once_per_year(year, name):
    """A yearly festival must never be missing or duplicated, whatever the tithi timing."""
    assert len(festival_dates(year, name)) == 1
