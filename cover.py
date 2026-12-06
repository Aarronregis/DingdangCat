"""两个项目会算的结构，收成一份。

起例只回答成立、不成立、缺料、待人工、原文待核、仅记录。
不写吉凶句子。神煞表、冲合刑、五行分数、纳音、旬空、十二长生都在这里。
"""

from structure import (
    BRANCHES,
    JIAZI,
    STEMS,
    TIANYI,
    YIMA,
    exposed_gods,
    pattern_flags,
    shishen,
)

HIT, MISS, NA, MANUAL, TEXT, NOTE = "命中", "不成立", "缺料", "待人工", "原文待核", "仅记录"

NAYIN = [
    "海中金", "炉中火", "大林木", "路旁土", "剑锋金", "山头火",
    "涧下水", "城头土", "白蜡金", "杨柳木", "泉中水", "屋上土",
    "霹雳火", "松柏木", "长流水", "沙中金", "山下火", "平地木",
    "壁上土", "金箔金", "覆灯火", "天河水", "大驿土", "钗钏金",
    "桑柘木", "大溪水", "沙中土", "天上火", "石榴木", "大海水",
]
HIDDEN = {
    "子": ["癸"], "丑": ["己", "癸", "辛"], "寅": ["甲", "丙", "戊"], "卯": ["乙"],
    "辰": ["戊", "乙", "癸"], "巳": ["丙", "戊", "庚"], "午": ["丁", "己"],
    "未": ["己", "丁", "乙"], "申": ["庚", "壬", "戊"], "酉": ["辛"],
    "戌": ["戊", "辛", "丁"], "亥": ["壬", "甲"],
}
WEIGHT = {
    "子": {"癸": 8}, "丑": {"己": 5, "癸": 2, "辛": 1}, "寅": {"甲": 5, "丙": 2, "戊": 1},
    "卯": {"乙": 8}, "辰": {"戊": 5, "乙": 2, "癸": 1}, "巳": {"丙": 5, "戊": 2, "庚": 1},
    "午": {"丁": 5, "己": 3}, "未": {"己": 5, "丁": 2, "乙": 1}, "申": {"庚": 5, "壬": 2, "戊": 1},
    "酉": {"辛": 8}, "戌": {"戊": 5, "辛": 2, "丁": 1}, "亥": {"壬": 5, "甲": 3},
}
STEM_ELEM = {stem: "木火土金水"[i // 2] for i, stem in enumerate(STEMS)}
BRANCH_ELEM = dict(zip(BRANCHES, "水土木木土火火土金金土水"))
YANG = set("甲丙戊庚壬")
GEN = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}
CHONG_STEM = {"甲": "庚", "庚": "甲", "乙": "辛", "辛": "乙", "丙": "壬", "壬": "丙", "丁": "癸", "癸": "丁"}

JIFENG = {"寅": "甲", "卯": "乙", "辰": "戊", "巳": "丙", "午": "丁", "未": "己",
          "申": "庚", "酉": "辛", "戌": "戊", "亥": "壬", "子": "癸", "丑": "己"}
POSHA = {"卯": "午", "丑": "辰", "子": "酉", "未": "戌"}
TIANXING = {"子": "乙", "丑": "乙", "寅": "庚", "卯": "辛", "辰": "辛", "巳": "壬",
            "午": "癸", "未": "癸", "申": "丙", "酉": "丁", "戌": "丁"}
LEITING = {1: "子", 7: "子", 2: "寅", 8: "寅", 3: "辰", 9: "辰", 4: "午", 10: "午", 6: "戌", 12: "戌"}
ZIYI = {("戌", "巳"), ("辰", "亥"), ("寅", "未"), ("卯", "申"), ("午", "丑"), ("子", "酉")}
XIAHAI = {("申", "亥"), ("巳", "寅")}
ZIPING = {"甲": "庚", "丁": "癸", "戊": "甲", "丙": "壬", "壬": "戊", "癸": "己"}
GUIXIAN = {"火": {"甲申", "乙酉", "癸亥"}, "金": {"乙亥", "戊子", "己丑"},
           "水": {"戊寅", "己卯", "丁巳"}, "土": {"庚寅", "辛卯", "丁巳"},
           "木": {"辛巳", "甲午", "壬申"}}
GROUP3 = {b: name for name, text in (("生", "寅申巳亥"), ("旺", "子午卯酉"), ("库", "辰戌丑未")) for b in text}
JIJIAO = {"甲": "申", "乙": "酉", "丙": "子", "丁": "亥", "庚": "午", "辛": "巳",
          "戊": "寅", "己": "卯", "壬": "辰戌", "癸": "丑未"}
SHIE = {"甲辰", "乙巳", "丙申", "丁亥", "庚辰", "戊戌", "癸亥", "辛巳", "壬申", "己丑"}
GUASU = {("寅", "丑"), ("巳", "辰"), ("申", "未"), ("亥", "戌")}
XUEGUANG = {("子", "戌"), ("丑", "卯"), ("辰", "午"), ("未", "酉")}
BAIHU = {("申", "子", "辰"): "午", ("巳", "酉", "丑"): "卯", ("寅", "午", "戌"): "子", ("亥", "卯", "未"): "酉"}
ANJIN = {"子午卯酉": "巳", "寅申巳亥": "酉", "辰戌丑未": "丑"}
QUJIAO = {"乙巳", "乙丑", "己巳", "己丑"}
LIUHE = {tuple(sorted(p)) for p in ("子丑", "寅亥", "卯戌", "辰酉", "巳申", "午未")}
SANHE = [("申", "子", "辰"), ("亥", "卯", "未"), ("寅", "午", "戌"), ("巳", "酉", "丑")]
SANHUI = [("寅", "卯", "辰"), ("巳", "午", "未"), ("申", "酉", "戌"), ("亥", "子", "丑")]
XING = [("寅", "巳", "申"), ("丑", "戌", "未")]
HAI = {tuple(sorted(p)) for p in ("子未", "丑午", "寅巳", "卯辰", "申亥", "酉戌")}
PO = {tuple(sorted(p)) for p in ("子酉", "丑辰", "寅亥", "卯午", "巳申", "未戌")}
CHANGSHENG_START = {"甲": "亥", "乙": "午", "丙": "寅", "丁": "酉", "戊": "寅", "己": "酉",
                    "庚": "巳", "辛": "子", "壬": "申", "癸": "卯"}
CHANGSHENG = ["长生", "沐浴", "冠带", "临官", "帝旺", "衰", "病", "死", "墓", "绝", "胎", "养"]
LU = {"甲": "寅", "乙": "卯", "丙": "巳", "丁": "午", "戊": "巳", "己": "午",
      "庚": "申", "辛": "酉", "壬": "亥", "癸": "子"}
YEAR_STAR = {
    "孤辰": {"子": "寅", "丑": "寅", "寅": "巳", "卯": "巳", "辰": "巳", "巳": "申",
             "午": "申", "未": "申", "申": "亥", "酉": "亥", "戌": "亥", "亥": "寅"},
    "寡宿": {"子": "戌", "丑": "戌", "寅": "丑", "卯": "丑", "辰": "丑", "巳": "辰",
             "午": "辰", "未": "辰", "申": "未", "酉": "未", "戌": "未", "亥": "戌"},
    "大耗": {"子": "巳未", "丑": "午申", "寅": "未酉", "卯": "申戌", "辰": "酉亥", "巳": "戌子",
             "午": "亥丑", "未": "子寅", "申": "丑卯", "酉": "寅辰", "戌": "卯巳", "亥": "辰午"},
}
MONTH_STAR = {
    "天德": {"子": "巳", "丑": "庚", "寅": "丁", "卯": "申", "辰": "壬", "巳": "辛",
             "午": "亥", "未": "甲", "申": "癸", "酉": "寅", "戌": "丙", "亥": "乙"},
    "月德": {"子": "壬", "丑": "庚", "寅": "丙", "卯": "甲", "辰": "壬", "巳": "庚",
             "午": "丙", "未": "甲", "申": "壬", "酉": "庚", "戌": "丙", "亥": "甲"},
}
DAY_STAR = {
    "将星": {"子": "子", "丑": "酉", "寅": "午", "卯": "卯", "辰": "子", "巳": "酉",
             "午": "午", "未": "卯", "申": "子", "酉": "酉", "戌": "午", "亥": "卯"},
    "华盖": {"子": "辰", "丑": "丑", "寅": "戌", "卯": "未", "辰": "辰", "巳": "丑",
             "午": "戌", "未": "未", "申": "辰", "酉": "丑", "戌": "戌", "亥": "未"},
    "劫煞": {"子": "巳", "丑": "寅", "寅": "亥", "卯": "申", "辰": "巳", "巳": "寅",
             "午": "亥", "未": "申", "申": "巳", "酉": "寅", "戌": "亥", "亥": "申"},
    "亡神": {"子": "亥", "丑": "申", "寅": "巳", "卯": "寅", "辰": "亥", "巳": "申",
             "午": "巳", "未": "寅", "申": "亥", "酉": "申", "戌": "巳", "亥": "寅"},
    "桃花": {"子": "酉", "丑": "午", "寅": "卯", "卯": "子", "辰": "酉", "巳": "午",
             "午": "卯", "未": "子", "申": "酉", "酉": "午", "戌": "卯", "亥": "子"},
}
STEM_STAR = {
    "文昌": {"甲": "巳", "乙": "午", "丙": "申", "丁": "酉", "戊": "申", "己": "酉",
             "庚": "亥", "辛": "子", "壬": "寅", "癸": "丑"},
    "文昌另表": {"甲": "午", "乙": "巳", "丙": "申", "丁": "酉", "戊": "申", "己": "酉",
                 "庚": "戌", "辛": "亥", "壬": "寅", "癸": "卯"},
    "阳刃": {"甲": "卯", "丙": "午", "戊": "午", "庚": "酉", "壬": "子"},
    "红艳": {"甲": "午", "乙": "午", "丙": "寅", "丁": "未", "戊": "辰", "己": "辰",
             "庚": "戌", "辛": "酉", "壬": "子", "癸": "申"},
}
# 另一套天乙只给一个字，和日干双字表不同。
TIANYI_ONE = {"甲": "未", "乙": "申", "丙": "酉", "丁": "亥", "戊": "丑", "己": "子",
              "庚": "丑", "辛": "寅", "壬": "卯", "癸": "巳"}
POSITIONS = ["年", "月", "日", "时"]


def _step(branch, n):
    return BRANCHES[(BRANCHES.index(branch) + n) % 12]


def _chong(branch):
    return _step(branch, 6)


def nayin(pillar):
    return NAYIN[JIAZI.index(pillar) // 2]


def nayin_element(pillar):
    return nayin(pillar)[-1]


def xun_kong(pillar):
    index = JIAZI.index(pillar)
    start = (index - index % 10) % 12
    return {BRANCHES[(start + 10) % 12], BRANCHES[(start + 11) % 12]}


def xun_head(pillar):
    index = JIAZI.index(pillar)
    return JIAZI[index - index % 10]


def _count(text, chars):
    return sum(1 for char in text if char in chars)


def _has_element(pillars, element):
    stems = [pillar[0] for pillar in pillars]
    branches = [pillar[1] for pillar in pillars]
    if any(STEM_ELEM[stem] == element for stem in stems):
        return True
    for branch in branches:
        if BRANCH_ELEM[branch] == element:
            return True
        if any(STEM_ELEM[stem] == element for stem in HIDDEN[branch]):
            return True
    return False


def element_count(pillars):
    """天干和藏干各计一字。月支不重复。这是另一套五行统计。"""
    counts = {name: 0 for name in "木火土金水"}
    for pillar in pillars:
        counts[STEM_ELEM[pillar[0]]] += 1
        for stem in HIDDEN[pillar[1]]:
            counts[STEM_ELEM[stem]] += 1
    return counts


def element_scores(pillars):
    """天干各 5 分。四柱地支按藏干权重，月支再算一次。"""
    scores = {name: 0 for name in "木火土金水"}
    for pillar in pillars:
        scores[STEM_ELEM[pillar[0]]] += 5
    for branch in [pillar[1] for pillar in pillars] + [pillars[1][1]]:
        for stem, weight in WEIGHT[branch].items():
            scores[STEM_ELEM[stem]] += weight
    return scores


def changsheng(day_stem, branch):
    start = BRANCHES.index(CHANGSHENG_START[day_stem])
    step = 1 if day_stem in YANG else -1
    distance = (BRANCHES.index(branch) - start) * step % 12
    return CHANGSHENG[distance]


def relations(pillars):
    branches = [pillar[1] for pillar in pillars]
    found = {name: [] for name in ("六冲", "六合", "三合", "三会", "三刑", "六害", "六破", "自刑")}
    for i in range(4):
        for j in range(i + 1, 4):
            pair = tuple(sorted((branches[i], branches[j])))
            label = POSITIONS[i] + POSITIONS[j]
            if _chong(branches[i]) == branches[j]:
                found["六冲"].append(label + branches[i] + branches[j])
            if pair in LIUHE:
                found["六合"].append(label)
            if pair in HAI:
                found["六害"].append(label)
            if pair in PO:
                found["六破"].append(label)
            if branches[i] == branches[j] and branches[i] in "辰午酉亥":
                found["自刑"].append(label)
    present = set(branches)
    for group in SANHE:
        if set(group) <= present:
            found["三合"].append("".join(group))
    for group in SANHUI:
        if set(group) <= present:
            found["三会"].append("".join(group))
    for group in XING:
        if set(group) <= present:
            found["三刑"].append("".join(group))
    if branches[2] == "子" and branches[3] == "卯" or branches[2] == "卯" and branches[3] == "子":
        pass
    if "子" in present and "卯" in present and "子卯" not in "".join(found["三刑"]):
        found["三刑"].append("子卯")
    return {name: items for name, items in found.items() if items}


def _where(branches, target):
    return [POSITIONS[i] for i, branch in enumerate(branches) if branch in target]


def marks(pillars):
    """神煞只记落在哪一柱。两套表都留，不合并成一个名字。"""
    stems = [pillar[0] for pillar in pillars]
    branches = [pillar[1] for pillar in pillars]
    out = {}
    for name, table in YEAR_STAR.items():
        want = table[branches[0]]
        hit = _where(branches, want)
        if hit:
            out[name] = hit
    for name, table in MONTH_STAR.items():
        want = table[branches[1]]
        places = []
        for i, pillar in enumerate(pillars):
            if want in pillar:
                places.append(POSITIONS[i])
        if places:
            out[name] = places
    for name, table in DAY_STAR.items():
        hit = _where(branches, table[branches[2]])
        if hit:
            out[name] = hit
    for name, table in STEM_STAR.items():
        want = table.get(stems[2], "")
        if want:
            hit = _where(branches, want)
            if hit:
                out[name] = hit
    one = TIANYI_ONE[stems[2]]
    if one in branches:
        out["天乙单字"] = _where(branches, one)
    both = TIANYI[stems[2]]
    hit = _where(branches, both)
    if hit:
        out["天乙"] = hit
    lu = LU[stems[2]]
    if lu in branches:
        out["禄"] = _where(branches, lu)
    horses = []
    if any(branch == YIMA[branches[2]] for branch in branches):
        horses.append("日支")
    if any(branch == YIMA[branches[0]] for branch in branches):
        horses.append("年支")
    if horses:
        out["驿马"] = horses
    return out


def sp_status(pillars, gender=None, dayun=None, liunian=None):
    """49 条起例的状态。大运、流年不给时，依赖运岁的条目会是缺料或不成立。"""
    pillars = list(pillars)
    stems = [pillar[0] for pillar in pillars]
    branches = [pillar[1] for pillar in pillars]
    dayun = [item for item in (dayun or []) if item in JIAZI]
    liunian = [item for item in (liunian or []) if item in JIAZI]
    yun_branches = branches + [item[1] for item in dayun + liunian]
    text = "".join(stems) + "".join(branches)
    year, month, day, hour = pillars

    def status_of(rule_id):
        return _rules[rule_id]()

    def r001():
        if not {"寅", "午", "戌"} <= set(branches):
            return MISS
        if not any(stem in "丙丁" for stem in stems):
            return MISS
        if _count(text, "丙丁寅午戌") < 5:
            return MISS
        if _has_element(pillars, "水"):
            return NA
        return HIT

    def r002():
        return HIT if _count(text, "丙丁寅午戌") >= 5 else MISS

    def r003():
        want = JIFENG[branches[1]]
        return HIT if stems[2] == stems[3] == want else MISS

    def r004():
        want = POSHA.get(branches[0])
        return HIT if want and branches[3] == want else MISS

    def r005():
        if branches[0] == "亥":
            return TEXT
        if stems[3] in "甲己":
            return MISS
        return HIT if stems[3] == TIANXING[branches[0]] else MISS

    def r006():
        return HIT if stems[3] in "甲己" else MISS

    def r007():
        month_index = (BRANCHES.index(branches[1]) - BRANCHES.index("寅")) % 12 + 1
        if month_index not in LEITING:
            return TEXT
        return HIT if branches[3] == LEITING[month_index] else MISS

    def r008():
        want = _chong(_step(branches[0], -1))
        return HIT if want in branches else MISS

    def r009():
        want = _step(branches[0], 5)
        return HIT if want in (branches[2], branches[3]) else MISS

    def r010():
        if {"巳", "酉", "丑", "申"} <= set(branches):
            return HIT
        if "申" not in branches or not ({"巳", "酉", "丑"} & set(branches)):
            return MISS
        if {"巳", "酉", "丑"} <= set(yun_branches):
            return HIT
        return NA

    def r011():
        return HIT if _chong(branches[2]) == branches[3] else MISS

    def r012():
        pair = (branches[0], branches[3])
        return HIT if pair in ZIYI or (pair[1], pair[0]) in ZIYI else MISS

    def r013():
        if branches[0] == "丑":
            want = set("辰戌丑未")
        elif branches[0] == "酉":
            want = set("寅申巳亥")
        else:
            return MISS
        return HIT if branches[2] in want or branches[3] in want else MISS

    def r014():
        return MANUAL

    def r015():
        if _count(text, "甲丙丁壬") < 3:
            return MISS
        empty = xun_kong(day)
        count = sum(1 for i in (0, 1, 3) if branches[i] in empty)
        if branches[2] in xun_kong(year):
            count += 1
        return HIT if count >= 2 else MISS

    def r016():
        if day != "己巳":
            return MISS
        return HIT if {"巳", "酉", "丑"} <= set(branches) else MISS

    def r017():
        return HIT if sum(1 for pillar in pillars if pillar in QUJIAO) >= 2 else MISS

    def r018():
        return HIT if _count(text, "甲辛卯午申") >= 3 else MISS

    def r019():
        return MANUAL

    def r020():
        return MANUAL

    def r021():
        return HIT if (branches[2], branches[3]) in XIAHAI else MISS

    def r022():
        want = ZIPING.get(stems[2])
        if not want:
            return MISS
        return HIT if want in stems[:2] + stems[3:] else MISS

    def r023():
        element = nayin_element(year)
        want = {"金": "巳酉", "木": "巳酉", "火": "辰申", "水": "午戌", "土": "午戌"}[element]
        return HIT if branches[3] in want else MISS

    def r024():
        element = nayin_element(year)
        want = GUIXIAN[element]
        if hour in want:
            return HIT
        if any(item in want for item in dayun + liunian):
            return HIT
        return MISS

    def r025():
        return HIT if _chong(branches[0]) == branches[1] and _chong(branches[2]) == branches[3] else MISS

    def r026():
        if not (_chong(branches[0]) == branches[1] and _chong(branches[2]) == branches[3]):
            return MISS
        return HIT if GROUP3[branches[0]] != GROUP3[branches[2]] else MISS

    def r027():
        return HIT if KE[nayin_element(hour)] == nayin_element(year) else MISS

    def r028():
        return MANUAL

    def r029():
        want = JIJIAO[stems[2]]
        if not dayun:
            return NA
        return HIT if any(item[1] in want for item in dayun) else MISS

    def r030():
        want = _step(branches[2], 1)
        count = sum(1 for branch in (branches[0], branches[1], branches[3]) if branch == want)
        return HIT if count >= 2 else MISS

    def r031():
        want = _step(branches[2], -1)
        count = sum(1 for branch in (branches[0], branches[1], branches[3]) if branch == want)
        return HIT if count >= 2 else MISS

    def r032():
        if branches[0] != branches[1]:
            return MISS
        return HIT if branches[2] == _step(branches[0], 1) and branches[3] == _step(branches[0], 2) else MISS

    def r033():
        return HIT if day in SHIE else MISS

    def r034():
        if day not in SHIE:
            return MISS
        return HIT if _chong(branches[2]) == branches[0] else NOTE

    def r035():
        return HIT if {"戌", "亥"} <= set(branches) or {"辰", "巳"} <= set(branches) else MISS

    def r036():
        if gender not in ("男", "女"):
            return NA
        want = set("戌亥" if gender == "男" else "辰巳")
        return HIT if want <= {branches[2], branches[3]} else MISS

    def r037():
        pool = set(yun_branches)
        return HIT if {"戌", "亥"} <= pool and {"辰", "巳"} <= pool else MISS

    def r038():
        return HIT if (branches[2], branches[3]) in GUASU else MISS

    def r039():
        pair = (branches[2], branches[3])
        return HIT if pair in XUEGUANG or (pair[1], pair[0]) in XUEGUANG else MISS

    def r040():
        if gender not in ("男", "女"):
            return NA
        forward = (stems[0] in YANG and gender == "男") or (stems[0] not in YANG and gender == "女")
        gou, jiao = _step(branches[0], 3), _step(branches[0], -3)
        if not forward:
            gou, jiao = jiao, gou
        return HIT if gou in branches or jiao in branches else MISS

    def r041():
        for group, clash in BAIHU.items():
            if set(group) <= set(branches):
                return HIT if clash in yun_branches else NA
        return MISS

    def r042():
        want = next(value for key, value in ANJIN.items() if branches[0] in key)
        return HIT if branches[3] == want else MISS

    def r043():
        clash_stem = CHONG_STEM.get(stems[0])
        if not clash_stem:
            return TEXT
        if gender not in ("男", "女"):
            return NA
        clash = clash_stem + _chong(branches[0])
        index = JIAZI.index(clash)
        after = (stems[0] in YANG and gender == "男") or (stems[0] not in YANG and gender == "女")
        target = JIAZI[(index + (1 if after else -1)) % 60]
        pool = pillars[1:] + dayun + liunian
        return HIT if target in pool else MISS

    def r044():
        empty = xun_kong(day)
        hit = any(branches[i] in empty for i in (0, 1, 3))
        swap = branches[2] in xun_kong(year)
        return HIT if hit or swap else MISS

    def r045():
        head = xun_head(day)
        if head in ("甲子", "甲午"):
            return HIT if not _has_element(pillars, "水") else MISS
        if head in ("甲寅", "甲申"):
            return HIT if not _has_element(pillars, "金") else MISS
        return MISS

    def r046():
        if stems[2] not in YANG:
            return NA
        return MISS

    def r047():
        if stems[2] == "甲" and sum(1 for pillar in pillars if pillar in ("乙卯", "丁卯")) >= 2:
            return HIT
        return MISS

    def r048():
        return MISS

    def r049():
        for branch in (branches[0], branches[2]):
            if YIMA[branch] in branches:
                return HIT
        return MISS

    _rules = {f"R-SP-{i:03d}": locals()[f"r{i:03d}"] for i in range(1, 50)}
    return {rule_id: status_of(rule_id) for rule_id in _rules}


def chart_from_clock(year, month, day, hour, minute=0, male=True, day_change="zichu"):
    """公历钟点排盘。年月用节气，日时用子初或子正，两套换日都留下。"""
    from lunar_python import Solar

    from structure import four_pillars, year_pillar

    ec = Solar.fromYmdHms(year, month, day, hour, minute, 0).getLunar().getEightChar()
    year_gz = ec.getYear()
    month_branch = ec.getMonth()[1]
    lichun_year = year if year_pillar(year) == year_gz else year - 1
    if year_pillar(lichun_year) != year_gz:
        lichun_year = year + 1
    pillars = four_pillars(lichun_year, month_branch, year, month, day, hour, day_change)
    other = four_pillars(
        lichun_year, month_branch, year, month, day, hour,
        "zizheng" if day_change == "zichu" else "zichu",
    )
    chart = open_chart(pillars, "男" if male else "女")
    chart["clock"] = {"year": year, "month": month, "day": day, "hour": hour, "minute": minute, "male": male}
    chart["day_change"] = day_change
    chart["other_pillars"] = other
    chart["lunar_day_hour"] = [ec.getDay(), ec.getTime()]
    return chart


def open_chart(pillars, gender=None, dayun=None, liunian=None):
    """一份盘上，两边会算的结构一起给出。"""
    day = pillars[2][0]
    return {
        "pillars": list(pillars),
        "stem_gods": ["日主" if i == 2 else shishen(day, pillar[0]) for i, pillar in enumerate(pillars)],
        "branch_gods": [shishen(day, pillar[1]) for pillar in pillars],
        "hidden": [{stem: shishen(day, stem) for stem in HIDDEN[pillar[1]]} for pillar in pillars],
        "nayin": [nayin(pillar) for pillar in pillars],
        "kong": [sorted(xun_kong(pillar)) for pillar in pillars],
        "scores": element_scores(pillars),
        "counts": element_count(pillars),
        "changsheng": [changsheng(day, pillar[1]) for pillar in pillars],
        "relations": relations(pillars),
        "marks": marks(pillars),
        "patterns": pattern_flags(pillars),
        "exposed": exposed_gods(pillars),
        "rules": sp_status(pillars, gender, dayun, liunian),
    }


def hits(chart):
    return sorted(rule_id for rule_id, status in chart["rules"].items() if status == HIT)
