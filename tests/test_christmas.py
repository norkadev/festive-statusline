import re
import unittest

from src.themes import christmas


class ChristmasTest(unittest.TestCase):
    def test_tree_stays_centered_after_trimming_each_line(self):
        for frame in range(20):
            with self.subTest(frame=frame):
                output = christmas.render(frame, "Opus", "demo")
                plain = re.sub(r"\x1b\[[0-9;]*m", "", output)
                rows = [line.strip() for line in plain.splitlines()]
                self.assertEqual(len(rows), 5)
                self.assertIn(rows[0][6], "★✦")
                for y in range(1, 4):
                    self.assertEqual(rows[y].index("/"), 6 - y)
                    self.assertEqual(rows[y].index("\\"), 6 + y)
                self.assertEqual(rows[4][5:8], "|||")
                self.assertEqual(rows[0][16:], "Feliz Navidad 🎄")
                self.assertEqual(rows[1][16:], "Opus · demo")
