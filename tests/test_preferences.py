import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import calendar_engine
import main


class PreferencesTest(unittest.TestCase):
    def render(self, config, locale="es_MX.UTF-8"):
        with tempfile.TemporaryDirectory(prefix="festive test ") as tmp:
            if config is not None:
                path = Path(tmp) / "festive-statusline.json"
                path.write_text(config, encoding="utf-8-sig")
            env = dict(os.environ, CLAUDE_CONFIG_DIR=tmp, FESTIVE_DATE="2026-12-25",
                       LANG=locale, LC_ALL="", LC_MESSAGES="")
            output = subprocess.check_output(
                [sys.executable, "-B", str(ROOT / "src/main.py")],
                env=env, input=b'{"model":{"display_name":"Opus"},"cwd":"/demo"}'
            ).decode("utf-8")
        self.assertEqual(len(output.splitlines()), 5)
        self.assertIn("Opus · demo", output)
        return output.splitlines()[0]

    def test_language(self):
        self.assertIn("Feliz Navidad", self.render(None))
        self.assertIn("Merry Christmas", self.render("{}", "fr_FR"))
        self.assertIn("Merry Christmas", self.render('{"language":"en"}'))
        self.assertIn("Feliz Navidad", self.render('{"language":"es"}', "en_US"))
        with patch.dict(os.environ, {}, clear=True), patch.object(
                main.locale, "getlocale", return_value=("Spanish_Spain", "1252")):
            self.assertEqual(main.language("auto"), "es")

    def test_preferences(self):
        self.assertIn("Claude Code", self.render('{"disabled":["christmas"]}'))
        config = {"disabled": ["may_fourth"], "theme": "may_fourth", "language": "en"}
        self.assertIn("May the Fourth", self.render(json.dumps(config)))
        for bad in ("{", "[]", '{"theme":"unknown","disabled":true}'):
            self.assertIn("Feliz Navidad", self.render(bad))

    def test_catalog(self):
        for key, theme in calendar_engine.THEMES.items():
            for frame in (0, 5):
                greetings = [theme.render(frame, "Opus", "demo", lang).splitlines()[0]
                             for lang in ("es", "en")]
                self.assertEqual(greetings[0] == greetings[1], key == "default", key)
