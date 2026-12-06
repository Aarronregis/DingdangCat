"""网页上的六条条件必须和 structure.pattern_flags 同一结果。"""

import json
import subprocess
import unittest
from pathlib import Path

from structure import pattern_flags


ROOT = Path(__file__).resolve().parents[1]


def js_flags(pillars):
    raw = subprocess.check_output(
        [
            "node",
            "-e",
            "const f=require('./web/flags.js');"
            "process.stdout.write(JSON.stringify(f.patternFlags(process.argv[1].split(','))))",
            ",".join(pillars),
        ],
        cwd=ROOT,
        text=True,
    )
    return json.loads(raw)


class FlagsJsTest(unittest.TestCase):
    def test_matches_python_on_ledger_and_synthetic_charts(self):
        charts = [
            ["甲子", "乙亥", "庚戌", "癸未"],
            ["丁巳", "己酉", "癸未", "壬戌"],
            ["甲子", "甲戌", "乙巳", "癸未"],
            ["甲子", "乙亥", "辛亥", "戊子"],
            ["辛巳", "丙寅", "甲子", "丁卯"],
            ["辛巳", "庚寅", "甲子", "丁卯"],
            ["乙丑", "丙寅", "甲子", "丁酉"],
            ["丁亥", "己酉", "癸未", "壬戌"],
            ["壬子", "丙寅", "乙卯", "甲辰"],
            ["癸亥", "丁卯", "甲子", "乙丑"],
            ["甲子", "甲寅", "甲辰", "乙巳"],
            ["甲子", "丙寅", "甲辰", "乙巳"],
        ]
        for pillars in charts:
            self.assertEqual(js_flags(pillars), pattern_flags(pillars), pillars)


if __name__ == "__main__":
    unittest.main()
