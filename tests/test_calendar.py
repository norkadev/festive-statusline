import re
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from preview import DATES, get_theme


class CalendarTest(unittest.TestCase):
    def test_special_dates(self):
        for year, day in ((2024, 12), (2026, 13), (2100, 13)):
            for offset in (-1, 0, 1):
                theme = get_theme(date(year, 9, day + offset))
                self.assertEqual(theme.__name__, "themes.default" if offset else "themes.programmer")
        self.assertEqual(get_theme(date(2026, 12, 30)).__name__, "themes.christmas")
        self.assertEqual(get_theme(date(2026, 12, 31)).__name__, "themes.new_year_eve")

    def test_alignment(self):
        self.assertEqual(len(set(map(get_theme, DATES))), 15)
        for day in DATES:
            theme = get_theme(day)
            for frame in range(100):
                with self.subTest(day=day, frame=frame):
                    output = theme.render(frame, "Opus", "demo")
                    lines = re.sub(r"\x1b\[[0-9;]*m", "", output).splitlines()
                    self.assertEqual(len(lines), 5)
                    self.assertTrue(all(line == line.lstrip() for line in lines))
                    self.assertEqual(lines[1][16:], "Opus · demo")
                    self.assertEqual([len(line) for line in lines[2:]], [13] * 3)
