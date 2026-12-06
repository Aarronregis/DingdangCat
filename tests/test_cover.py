"""超集要和梁湘润起例的状态一致，并盖住另一套的神煞、分数、冲合。"""

import sys
import unittest
from pathlib import Path

from cover import HIT, chart_from_clock, element_scores, hits, marks, open_chart, relations, sp_status
from paipan_page import page_from_request


LXR = Path("/agent/repos/liangxiangrun-bazi/tools")
A1 = ["甲子", "乙亥", "庚戌", "癸未"]


class CoverTest(unittest.TestCase):
    def test_a1_keeps_scores_marks_and_relations(self):
        chart = open_chart(A1, "男")
        self.assertEqual(chart["scores"], {"木": 17, "火": 3, "土": 10, "金": 7, "水": 23})
        self.assertEqual(chart["counts"], {"木": 4, "火": 2, "土": 2, "金": 2, "水": 3})
        self.assertIn("天乙", chart["marks"])
        self.assertIn("六害", chart["relations"])
        self.assertEqual(len(chart["rules"]), 49)
        self.assertTrue(chart["nayin"][0].endswith("金"))

    def test_statuses_match_their_evaluator(self):
        if not (LXR / "shensha_calc.py").exists():
            self.skipTest("参考仓不在这台机器上")
        sys.path.insert(0, str(LXR))
        import shensha_calc

        samples = [case[0] for case in shensha_calc.SELF_CASES]
        samples.append(tuple(A1))
        samples.append(("丁巳", "己酉", "癸未", "壬戌"))
        for pillars in samples:
            theirs = {row["rule_id"]: row["status"] for row in shensha_calc.evaluate(pillars, gender="男")}
            ours = sp_status(pillars, "男")
            for rule_id, status in theirs.items():
                self.assertEqual(ours[rule_id], status, (pillars, rule_id, status, ours[rule_id]))
        for pillars, gender, dayun, liunian, expect in shensha_calc.SELF_CASES:
            ours = sp_status(pillars, gender, dayun, liunian)
            for rule_id, status in expect.items():
                self.assertEqual(ours[rule_id], status, (pillars, rule_id))

    def test_clock_page_uses_the_superset(self):
        afternoon = chart_from_clock(1984, 11, 12, 14, 0, True)
        self.assertEqual(afternoon["pillars"], ["甲子", "乙亥", "庚戌", "癸未"])
        near = chart_from_clock(1984, 11, 7, 13, 20, True)
        self.assertEqual(near["pillars"], ["甲子", "甲戌", "乙巳", "癸未"])
        late = chart_from_clock(1984, 11, 12, 23, 30, True)
        self.assertEqual(late["pillars"], ["甲子", "乙亥", "辛亥", "戊子"])
        self.assertEqual(late["other_pillars"][2:], ["庚戌", "丙子"])
        page = page_from_request({"year": "1984", "month": "11", "day": "12", "hour": "14", "minute": "0"})
        self.assertIn("甲子 乙亥 庚戌 癸未", page)
        self.assertIn("水23", page)
        self.assertIn("R-SP-035", page)
        self.assertIn('action="/paipan"', page)

    def test_union_is_wider_than_the_six_flags(self):
        chart = open_chart(A1, "男")
        self.assertGreater(len(chart["marks"]), 1)
        self.assertGreater(len(hits(chart)) + len(relations(A1)), 1)
        self.assertEqual(element_scores(A1)["水"], 23)
        self.assertIn(HIT, chart["rules"].values())


if __name__ == "__main__":
    unittest.main()
