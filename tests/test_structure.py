"""四柱、十神、大运顺逆用规则自算，再和两次排盘结果对照。"""

import unittest

from lunar_python import Solar

from structure import (
    day_pillar,
    dayun_forward,
    dayun_pillars,
    four_pillars,
    cai_yin_bingjian,
    guansha_hunza,
    guiren_zuo_yima,
    hour_pillar,
    month_pillar,
    pattern_flags,
    pillar_shishen,
    qiyun_from_minutes,
    shangguan_jian_guan,
    shangguan_pei_yin,
    tian_gan_liang_bijian,
    shishen,
    year_pillar,
)


# 节气月支事先取定。11 月 12 日在立冬后，11 月 7 日 13:20 在立冬前，9 月 23 日在白露后、寒露前。
CASES = [
    {
        "id": "A1",
        "clock": (1984, 11, 12, 14),
        "lichun_year": 1984,
        "month_branch": "亥",
        "male": True,
        "day_change": "zichu",
        "pillars": ["甲子", "乙亥", "庚戌", "癸未"],
        "stems": ["偏财", "正财", "日主", "伤官"],
        "branches": ["伤官", "食神", "偏印", "正印"],
        "first_dayun": "丙子",
    },
    {
        "id": "A2",
        "clock": (1977, 9, 23, 19),
        "lichun_year": 1977,
        "month_branch": "酉",
        "male": False,
        "day_change": "zichu",
        "pillars": ["丁巳", "己酉", "癸未", "壬戌"],
        "stems": ["偏财", "七杀", "日主", "劫财"],
        "branches": ["正财", "偏印", "七杀", "正官"],
        "first_dayun": "庚戌",
    },
    {
        "id": "A3",
        "clock": (1984, 11, 7, 13),
        "lichun_year": 1984,
        "month_branch": "戌",
        "male": True,
        "day_change": "zichu",
        "pillars": ["甲子", "甲戌", "乙巳", "癸未"],
        "stems": ["劫财", "劫财", "日主", "偏印"],
        "branches": ["偏印", "正财", "伤官", "偏财"],
        "first_dayun": "乙亥",
    },
]


class StructureRulesTest(unittest.TestCase):
    def test_day_anchors(self):
        self.assertEqual(day_pillar(2000, 1, 1), "戊午")
        self.assertEqual(day_pillar(1900, 1, 1), "甲戌")
        self.assertEqual(day_pillar(1984, 11, 12), "庚戌")
        self.assertEqual(day_pillar(1984, 11, 13), "辛亥")

    def test_year_cycle(self):
        self.assertEqual(year_pillar(1984), "甲子")
        self.assertEqual(year_pillar(1977), "丁巳")
        self.assertEqual(year_pillar(4), "甲子")

    def test_wuhu(self):
        self.assertEqual(month_pillar("甲", "亥"), "乙亥")
        self.assertEqual(month_pillar("丁", "酉"), "己酉")
        self.assertEqual(month_pillar("甲", "戌"), "甲戌")
        self.assertEqual(month_pillar("甲", "寅"), "丙寅")

    def test_wushu_uses_the_day_stem(self):
        self.assertEqual(hour_pillar("庚戌", 14), "癸未")
        self.assertEqual(hour_pillar("癸未", 19), "壬戌")
        self.assertEqual(hour_pillar("乙巳", 13), "癸未")
        self.assertEqual(hour_pillar("辛亥", 23), "戊子")
        self.assertEqual(hour_pillar("庚戌", 23), "丙子")

    def test_cases_match_both_engines_outside_late_zi(self):
        for case in CASES:
            year, month, day, hour = case["clock"]
            got = four_pillars(
                case["lichun_year"], case["month_branch"],
                year, month, day, hour, case["day_change"],
            )
            self.assertEqual(got, case["pillars"], case["id"])
            gods = pillar_shishen(got)
            self.assertEqual(gods["stems"], case["stems"], case["id"])
            self.assertEqual(gods["branches"], case["branches"], case["id"])
            forward = dayun_forward(got[0][0], case["male"])
            self.assertTrue(forward, case["id"])
            self.assertEqual(dayun_pillars(got[1], forward)[0], case["first_dayun"], case["id"])

    def test_lunar_eight_char_month_agrees(self):
        """月支取节令月，不用农历月。1984-11-07 13 时仍在立冬前，14 时已过。"""
        expected = {
            (1984, 11, 12, 14): "乙亥",
            (1977, 9, 23, 19): "己酉",
            (1984, 11, 7, 13): "甲戌",
            (1984, 11, 7, 14): "乙亥",
        }
        for (year, month, day, hour), month_gz in expected.items():
            lunar = Solar.fromYmdHms(year, month, day, hour, 0, 0).getLunar()
            eight = lunar.getEightChar().getMonth()
            self.assertEqual(eight, month_gz, (year, month, day, hour))
        boundary = Solar.fromYmdHms(1984, 11, 7, 13, 0, 0).getLunar()
        self.assertEqual(boundary.getMonthZhi(), "亥")
        self.assertEqual(boundary.getEightChar().getMonth(), "甲戌")

    def test_late_zi_zichu_is_consistent(self):
        got = four_pillars(1984, "亥", 1984, 11, 12, 23, "zichu")
        self.assertEqual(got, ["甲子", "乙亥", "辛亥", "戊子"])
        gods = pillar_shishen(got)
        self.assertEqual(gods["day_master"], "辛")
        self.assertEqual(gods["stems"], ["正财", "偏财", "日主", "正印"])
        self.assertEqual(gods["branches"], ["食神", "伤官", "伤官", "食神"])
        self.assertEqual(dayun_pillars(got[1], True)[0], "丙子")

    def test_late_zi_zizheng_is_the_other_consistent_pair(self):
        got = four_pillars(1984, "亥", 1984, 11, 12, 23, "zizheng")
        self.assertEqual(got, ["甲子", "乙亥", "庚戌", "丙子"])
        self.assertEqual(hour_pillar(got[2], 23), "丙子")

    def test_china_testing_late_zi_matches_neither_rule(self):
        """日柱停在庚戌，时干却用了辛日的戊子。两种换日法都不是这个组合。"""
        observed = ["甲子", "乙亥", "庚戌", "戊子"]
        self.assertNotEqual(four_pillars(1984, "亥", 1984, 11, 12, 23, "zichu"), observed)
        self.assertNotEqual(four_pillars(1984, "亥", 1984, 11, 12, 23, "zizheng"), observed)

    def test_shishen_is_determined_by_element_and_yinyang(self):
        self.assertEqual(shishen("甲", "甲"), "比肩")
        self.assertEqual(shishen("甲", "乙"), "劫财")
        self.assertEqual(shishen("甲", "丙"), "食神")
        self.assertEqual(shishen("甲", "丁"), "伤官")
        self.assertEqual(shishen("甲", "戊"), "偏财")
        self.assertEqual(shishen("甲", "己"), "正财")
        self.assertEqual(shishen("甲", "庚"), "七杀")
        self.assertEqual(shishen("甲", "辛"), "正官")
        self.assertEqual(shishen("甲", "壬"), "偏印")
        self.assertEqual(shishen("甲", "癸"), "正印")
        self.assertEqual(shishen("庚", "未"), "正印")
        self.assertEqual(shishen("庚", "戌"), "偏印")

    def test_collected_patterns_are_stem_or_branch_checks(self):
        # 甲日：丁为伤官，辛为正官，庚为七杀。藏在酉里的辛不算见官。
        self.assertTrue(shangguan_jian_guan(["辛巳", "丙寅", "甲子", "丁卯"]))
        self.assertTrue(guansha_hunza(["辛巳", "庚寅", "甲子", "丁卯"]))
        self.assertFalse(shangguan_jian_guan(["乙丑", "丙寅", "甲子", "丁酉"]))
        self.assertFalse(guansha_hunza(["乙丑", "丙寅", "甲子", "丁酉"]))
        # 癸日天乙在卯巳，未的驿马在巳。巳出现才算坐。
        self.assertTrue(guiren_zuo_yima(["丁巳", "己酉", "癸未", "壬戌"]))
        self.assertFalse(guiren_zuo_yima(["丁亥", "己酉", "癸未", "壬戌"]))
        # 账上四例：只有 1977-09-23 这一盘坐上了。
        flags = [
            pattern_flags(["甲子", "乙亥", "庚戌", "癸未"]),
            pattern_flags(["丁巳", "己酉", "癸未", "壬戌"]),
            pattern_flags(["甲子", "甲戌", "乙巳", "癸未"]),
            pattern_flags(["甲子", "乙亥", "辛亥", "戊子"]),
        ]
        self.assertEqual(
            [item["贵人坐驿马"] for item in flags],
            [False, True, False, False],
        )
        self.assertTrue(all(not item["伤官见官"] and not item["官杀混杂"] for item in flags))
        # 乙为阴日：丙是伤官，壬是正印，才算配印。甲日同样两神出现也不算。
        self.assertTrue(shangguan_pei_yin(["壬子", "丙寅", "乙卯", "甲辰"]))
        self.assertFalse(shangguan_pei_yin(["癸亥", "丁卯", "甲子", "乙丑"]))
        self.assertTrue(cai_yin_bingjian(["甲子", "乙亥", "辛亥", "戊子"]))
        self.assertFalse(cai_yin_bingjian(["甲子", "乙亥", "庚戌", "癸未"]))
        self.assertTrue(tian_gan_liang_bijian(["甲子", "甲寅", "甲辰", "乙巳"]))
        self.assertFalse(tian_gan_liang_bijian(["甲子", "丙寅", "甲辰", "乙巳"]))
        self.assertEqual(
            [item["财印并见"] for item in flags],
            [False, False, False, True],
        )
        self.assertTrue(all(not item["伤官配印"] and not item["天干两比肩"] for item in flags))

    def test_qiyun_unit_conversion(self):
        self.assertEqual(qiyun_from_minutes(3 * 24 * 60), (1, 0, 0))
        self.assertEqual(qiyun_from_minutes(24 * 60), (0, 4, 0))
        self.assertEqual(qiyun_from_minutes(2 * 60), (0, 0, 10))

    def test_lichun_year_boundary_via_lunar(self):
        """立春当天中午仍属上一年，立春次日中午进入新年。只核对年柱，不重算节气级数。"""
        before = Solar.fromYmdHms(1984, 2, 4, 12, 0, 0).getLunar().getEightChar()
        after = Solar.fromYmdHms(1984, 2, 5, 12, 0, 0).getLunar().getEightChar()
        self.assertEqual(before.getYear(), year_pillar(1983))
        self.assertEqual(after.getYear(), year_pillar(1984))
        self.assertEqual(before.getYear(), "癸亥")
        self.assertEqual(after.getYear(), "甲子")


if __name__ == "__main__":
    unittest.main()
