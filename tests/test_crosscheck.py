"""两种读法对打。数字必须能重算，不靠手写的印象。"""

import unittest
from pathlib import Path

from crosscheck import benqi_makes_shangguan, guansha_stem_split, yima_sample
from structure import (
    JIAZI,
    guansha_hunza,
    guansha_month_hour,
    guiren_zuo_yima,
    yima_seen,
)


ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
LXR = Path("/agent/repos/liangxiangrun-bazi/tools")


class CrosscheckTest(unittest.TestCase):
    def test_guansha_wide_reading_has_a_legal_counterexample(self):
        pillars = ["庚子", "甲寅", "甲午", "辛亥"]
        self.assertTrue(all(pillar in JIAZI for pillar in pillars))
        self.assertTrue(guansha_hunza(pillars))
        self.assertFalse(guansha_month_hour(pillars))
        split = guansha_stem_split()
        self.assertEqual(split["both"], 200)
        self.assertEqual(split["wide_only"], 340)
        self.assertEqual(split["example_stems"], ["庚", "甲", "甲", "辛"])

    def test_yima_year_reading_is_wider_and_matches_their_function(self):
        sample = yima_sample()
        self.assertEqual(sample["example"], ["壬戌", "丙申", "丁丑", "丙寅"])
        self.assertEqual(sample["day_only"], 1861)
        self.assertEqual(sample["year_or_day"], 2969)
        self.assertEqual(sample["year_only"], 1108)
        pillars = sample["example"]
        self.assertTrue(all(pillar in JIAZI for pillar in pillars))
        self.assertFalse(yima_seen(pillars, "day"))
        self.assertTrue(yima_seen(pillars, "year_or_day"))
        self.assertFalse(guiren_zuo_yima(pillars))
        self.assertIn("2969", PAGE)
        self.assertIn("1861", PAGE)
        self.assertIn("340", PAGE)
        if not (LXR / "shensha_calc.py").exists():
            self.skipTest("参考仓不在这台机器上")
        import sys
        sys.path.insert(0, str(LXR))
        import shensha_calc
        row = next(item for item in shensha_calc.evaluate(pillars) if item["rule_id"] == "R-SP-049")
        self.assertEqual(row["status"], "命中")
        absent = ["甲子", "乙亥", "庚戌", "癸未"]
        row = next(item for item in shensha_calc.evaluate(absent) if item["rule_id"] == "R-SP-049")
        self.assertNotEqual(row["status"], "命中")
        self.assertFalse(yima_seen(absent, "year_or_day"))

    def test_hidden_stem_can_fake_shangguan(self):
        pillars = ["甲申", "癸酉", "己丑", "乙巳"]
        self.assertTrue(all(pillar in JIAZI for pillar in pillars))
        self.assertTrue(benqi_makes_shangguan(pillars))


if __name__ == "__main__":
    unittest.main()
