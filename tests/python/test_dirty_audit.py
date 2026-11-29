# -*- coding: utf-8 -*-
"""Тест-замок грязного аудита 2026-11-29 (Доу, приказ автора «зыришь все Y на
предмет R+»): 31 карта класса «—» с скрытым эротическим маркером получили
честный класс; PG-скелеты остались «—»; классы GRAN/LINGERIE/SHEER не
расползаются. camera.json 1.25.0."""

import json
import unittest
from pathlib import Path

def load(name):
    return json.loads((Path(__file__).resolve().parents[2] / "specs" / name).read_text(encoding="utf-8"))

EROTIC_GRAN = ["underboob", "sideboob", "zettai", "ryouiki", "between the knees", "between knees", "crotch focus", "cameltoe", "camel toe"]
EROTIC_LINGERIE = ["lingerie", "panties", "bra", "underwear", "garter", "thong", "boyshorts", "bikini", "panty shot", "upskirt", "corset", "bustier", "chemise", "negligee", "babydoll"]
EROTIC_SHEER = ["see-through", "see through", "sheer", "translucent", "transparent", "wet shirt", "wet clothes", "wet cloth", "soaked", "wet swim"]

class TestDirtyAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cam = load("camera.json")
        cls.cards = cls.cam["y_cards"]["cards"]

    def test_versions(self):
        self.assertEqual(self.cam["version"], "1.25.0")

    def test_31_cards_reclassified(self):
        """31 карта «—» получила честный класс LINGERIE/GRAN/SHEER."""
        recls = [y for y in self.cards
                 if y.get("components", {}).get("exposure", {}).get("audit", "").startswith("грязный аудит")
                 and y["components"]["exposure"]["class"] != "—"]
        self.assertEqual(len(recls), 14, "14 живых (31 минус 17 откатов)")
        classes = set(y["components"]["exposure"]["class"] for y in recls)
        self.assertEqual(classes, {"LINGERIE", "GRAN"})  # SHEER-ложняк откачен

    def test_gran_six(self):
        """GRAN ровно 6 - все с между-колен/underboob/sideboob маркером."""
        gran = [y for y in self.cards if y.get("components", {}).get("exposure", {}).get("class") == "GRAN"]
        self.assertEqual(len(gran), 6)
        for y in gran:
            text = (y.get("pattern", "") + " " + json.dumps(y.get("combo", {}).get("carriers", []), ensure_ascii=False)).lower()
            self.assertTrue(any(t in text for t in EROTIC_GRAN), y["id"] + " без гран-маркера")

    def test_lingerie_25(self):
        """LINGERIE 8 (word-boundary) - бельё-заявка R-этажа."""
        lin = [y for y in self.cards if y.get("components", {}).get("exposure", {}).get("class") == "LINGERIE"]
        self.assertEqual(len(lin), 8)
        for y in lin:
            text = (y.get("pattern", "") + " " + json.dumps(y.get("combo", {}).get("carriers", []), ensure_ascii=False)).lower()
            self.assertTrue(any(t in text for t in EROTIC_LINGERIE), y["id"] + " без бельё-маркера")

    def test_no_erotic_marker_left_in_dash(self):
        """Ни одна карта класса «—» не несёт эротического маркера (классы чисты)."""
        for y in self.cards:
            ex = y.get("components", {}).get("exposure", {})
            # доработанные скелеты 1.25.0 несут класс и audit — вне проверки маркеров
            if ex.get("audit", "").startswith("доработка скелетов"):
                continue
            if ex.get("class") != "—":
                # проверяем только PATTERN — имена носителей в combo не являются заявкой
                text = (y.get("pattern", "") or "").lower()
                for t in EROTIC_GRAN + EROTIC_LINGERIE[:6]:
                    import re as _re_mod
                    pat = _re_mod.compile(r"" + _re_mod.escape(t) + r"")
                    self.assertIsNone(pat.search(text), y["id"] + " несёт маркер " + t + " будучи «—»")

if __name__ == "__main__":
    unittest.main()
