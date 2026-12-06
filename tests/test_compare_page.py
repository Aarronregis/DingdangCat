"""对照页要能看出两个项目的效果，并标明第一条规则还没收录。"""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / "web" / "index.html").read_text(encoding="utf-8")
QUEUE = (ROOT / "cases" / "rule-queue.yaml").read_text(encoding="utf-8")


class ComparePageTest(unittest.TestCase):
    def test_page_names_both_projects_and_four_clocks(self):
        self.assertIn("梁湘润项目", PAGE)
        self.assertIn("china-testing", PAGE)
        for label in ("11月12日 下午2点", "9月23日 晚上7点", "立冬旁边 下午1点20", "晚上 11 点半"):
            self.assertIn(label, PAGE)

    def test_late_zi_shows_the_mismatched_pair(self):
        self.assertIn("甲子　乙亥　辛亥　戊子", PAGE)
        self.assertIn("甲子　乙亥　庚戌　戊子", PAGE)

    def test_first_rule_is_open_and_not_collected(self):
        self.assertIn("伤官见官", PAGE)
        self.assertIn("建议先不收录", PAGE)
        self.assertIn("status: 待议", QUEUE)
        self.assertIn("建议先不收录", QUEUE)
        self.assertIn("癸未", QUEUE)


if __name__ == "__main__":
    unittest.main()
