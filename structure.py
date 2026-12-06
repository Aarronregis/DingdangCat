"""四柱与十神的固定算法。

年以立春为界，月以节为界，日柱用儒略日，时柱用五鼠遁。
十神只看日干和对方的五行、阴阳。这些步骤没有流派可讨论。
23:00–23:59 默认按子初换日：子时从 23:00 起，日柱和时干用同一个日。
子正（0:00 才换日）是另一个自洽开关，日柱和时干必须一起改。
"""

from datetime import date, timedelta

STEMS = list("甲乙丙丁戊己庚辛壬癸")
BRANCHES = list("子丑寅卯辰巳午未申酉戌亥")
JIAZI = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]

# 五虎遁：年干 → 寅月天干。甲己丙、乙庚戊、丙辛庚、丁壬壬、戊癸甲。
WUHU = {
    "甲": "丙", "己": "丙",
    "乙": "戊", "庚": "戊",
    "丙": "庚", "辛": "庚",
    "丁": "壬", "壬": "壬",
    "戊": "甲", "癸": "甲",
}
# 五鼠遁：日干 → 子时天干。甲己甲、乙庚丙、丙辛戊、丁壬庚、戊癸壬。
WUSHU = {
    "甲": "甲", "己": "甲",
    "乙": "丙", "庚": "丙",
    "丙": "戊", "辛": "戊",
    "丁": "庚", "壬": "庚",
    "戊": "壬", "癸": "壬",
}
# 地支本气。十神看地支时只用本气。
BENQI = {
    "子": "癸", "丑": "己", "寅": "甲", "卯": "乙",
    "辰": "戊", "巳": "丙", "午": "丁", "未": "己",
    "申": "庚", "酉": "辛", "戌": "戊", "亥": "壬",
}
WX = {stem: "木火土金水"[i // 2] for i, stem in enumerate(STEMS)}


def julian_day(year, month, day):
    """公历正午的儒略日数。"""
    a = (14 - month) // 12
    yy = year + 4800 - a
    mm = month + 12 * a - 3
    return day + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045


def year_pillar(lichun_year):
    """立春已经归年之后的干支年。公元 4 年为甲子。"""
    return JIAZI[(lichun_year - 4) % 60]


def month_pillar(year_stem, month_branch):
    """五虎遁。month_branch 是已经按节取定的月支。"""
    if year_stem not in WUHU:
        raise ValueError(year_stem)
    if month_branch not in BRANCHES:
        raise ValueError(month_branch)
    offset = (BRANCHES.index(month_branch) - BRANCHES.index("寅")) % 12
    stem = STEMS[(STEMS.index(WUHU[year_stem]) + offset) % 10]
    return stem + month_branch


def day_pillar(year, month, day):
    """日柱。2000-01-01 戊午、1900-01-01 甲戌两个锚点必须一致。"""
    base = JIAZI.index("戊午")
    index = (base + julian_day(year, month, day) - julian_day(2000, 1, 1)) % 60
    other = (JIAZI.index("甲戌") + julian_day(year, month, day) - julian_day(1900, 1, 1)) % 60
    if index != other:
        raise RuntimeError("日柱两个锚点不一致")
    return JIAZI[index]


def hour_branch(hour):
    """时辰。23 点与 0 点都是子。"""
    if not 0 <= hour <= 23:
        raise ValueError(hour)
    return BRANCHES[((hour + 1) // 2) % 12]


def hour_pillar(day_ganzhi, hour):
    """五鼠遁。day_ganzhi 必须是已经按换日规则取定的日柱。"""
    day_stem = day_ganzhi[0]
    branch = hour_branch(hour)
    stem = STEMS[(STEMS.index(WUSHU[day_stem]) + BRANCHES.index(branch)) % 10]
    return stem + branch


def chart_day(year, month, day, hour, day_change="zichu"):
    """返回用于日柱和时干的公历日。

    zichu：23:00 起换日，和子时的起点一致。
    zizheng：0:00 才换日。两种算法各自自洽，不能只改日柱、不改时干。
    """
    current = date(year, month, day)
    if day_change == "zichu" and hour >= 23:
        return current + timedelta(days=1)
    if day_change != "zizheng" and day_change != "zichu":
        raise ValueError(day_change)
    return current


def four_pillars(lichun_year, month_branch, year, month, day, hour, day_change="zichu"):
    """年月日时。月支、立春年份由节气事先定好，本函数不再猜测节气时刻。"""
    year_gz = year_pillar(lichun_year)
    month_gz = month_pillar(year_gz[0], month_branch)
    used = chart_day(year, month, day, hour, day_change)
    day_gz = day_pillar(used.year, used.month, used.day)
    hour_gz = hour_pillar(day_gz, hour)
    return [year_gz, month_gz, day_gz, hour_gz]


def shishen(day_stem, other):
    """以日干为我。other 是天干，或地支（取本气）。"""
    if other in BENQI:
        other = BENQI[other]
    if day_stem not in STEMS or other not in STEMS:
        raise ValueError((day_stem, other))
    same_yinyang = (STEMS.index(day_stem) % 2) == (STEMS.index(other) % 2)
    relation = ("木火土金水".index(WX[other]) - "木火土金水".index(WX[day_stem])) % 5
    table = {
        0: ("比肩", "劫财"),
        1: ("食神", "伤官"),
        2: ("偏财", "正财"),
        3: ("七杀", "正官"),
        4: ("偏印", "正印"),
    }
    return table[relation][0 if same_yinyang else 1]


def pillar_shishen(pillars):
    """四柱天干十神、地支本气十神。日干本身记为日主。"""
    day_stem = pillars[2][0]
    stems = []
    branches = []
    for index, pillar in enumerate(pillars):
        stems.append("日主" if index == 2 else shishen(day_stem, pillar[0]))
        branches.append(shishen(day_stem, pillar[1]))
    return {"day_master": day_stem, "stems": stems, "branches": branches}


def dayun_forward(year_stem, male):
    """阳年男、阴年女顺排；阴年男、阳年女逆排。"""
    yang = STEMS.index(year_stem) % 2 == 0
    return yang if male else not yang


def dayun_pillars(month_ganzhi, forward, count=12):
    """从月柱顺或逆，第一步是下一柱，不含月柱本身。"""
    start = JIAZI.index(month_ganzhi)
    step = 1 if forward else -1
    return [JIAZI[(start + step * k) % 60] for k in range(1, count + 1)]


# 日干查天乙。甲戊庚在丑未，乙己在子申，丙丁在亥酉，壬癸在卯巳，辛在寅午。
TIANYI = {
    "甲": "丑未", "戊": "丑未", "庚": "丑未",
    "乙": "子申", "己": "子申",
    "丙": "亥酉", "丁": "亥酉",
    "辛": "寅午",
    "壬": "卯巳", "癸": "卯巳",
}
# 日支所在三合局的驿马。寅午戌在申，亥卯未在巳，申子辰在寅，巳酉丑在亥。
YIMA = {
    "寅": "申", "午": "申", "戌": "申",
    "亥": "巳", "卯": "巳", "未": "巳",
    "申": "寅", "子": "寅", "辰": "寅",
    "巳": "亥", "酉": "亥", "丑": "亥",
}


def exposed_gods(pillars):
    """四柱天干相对日干的十神。日干本身不算。"""
    day = pillars[2][0]
    return [shishen(day, pillar[0]) for index, pillar in enumerate(pillars) if index != 2]


def shangguan_jian_guan(pillars):
    """伤官和正官都透在天干上。藏干不算，也不据此断吉凶。"""
    gods = exposed_gods(pillars)
    return "伤官" in gods and "正官" in gods


def guansha_hunza(pillars):
    """正官和七杀都透在天干上。藏干不算，也不据此断婚配。"""
    gods = exposed_gods(pillars)
    return "正官" in gods and "七杀" in gods


def guiren_zuo_yima(pillars):
    """日支取出的驿马，正好也是日干的天乙，而且这支出现在四柱里。

    贵人按日干查，驿马按日支查。两样落在同一地支上，才叫坐。
    """
    day_stem = pillars[2][0]
    day_branch = pillars[2][1]
    horse = YIMA[day_branch]
    if horse not in TIANYI[day_stem]:
        return False
    return any(pillar[1] == horse for pillar in pillars)


def _yin_day(pillars):
    return pillars[2][0] in "乙丁己辛癸"


def shangguan_pei_yin(pillars):
    """阴日主，天干同时有伤官和印。阳日主不算。不据此说生财或配印哪样更好。"""
    if not _yin_day(pillars):
        return False
    gods = exposed_gods(pillars)
    return "伤官" in gods and ("正印" in gods or "偏印" in gods)


def cai_yin_bingjian(pillars):
    """天干同时有财和印。正偏都算。不据此说贪财或人品。"""
    gods = exposed_gods(pillars)
    has_cai = "正财" in gods or "偏财" in gods
    has_yin = "正印" in gods or "偏印" in gods
    return has_cai and has_yin


def tian_gan_liang_bijian(pillars):
    """年、月、时三干里，比肩出现两次。不据此说性格。"""
    return exposed_gods(pillars).count("比肩") >= 2


def guansha_month_hour(pillars):
    """月干和时干恰好一个正官、一个七杀。

    梁湘润程序里这条和「任意两干都算」不是同一个判定。
    """
    day = pillars[2][0]
    pair = {shishen(day, pillars[1][0]), shishen(day, pillars[3][0])}
    return pair == {"正官", "七杀"}


def yima_seen(pillars, source):
    """驿马这支是否出现在四柱里。

    day：只按日支取，和查表规定一致。
    year_or_day：年支或日支取到都算，和他们的起例函数一致。
    """
    if source == "day":
        horses = {YIMA[pillars[2][1]]}
    elif source == "year_or_day":
        horses = {YIMA[pillars[0][1]], YIMA[pillars[2][1]]}
    else:
        raise ValueError(source)
    return any(pillar[1] in horses for pillar in pillars)


def pattern_flags(pillars):
    """已收录的盘面条件。真假只看四柱，不带断语。"""
    return {
        "伤官见官": shangguan_jian_guan(pillars),
        "官杀混杂": guansha_hunza(pillars),
        "贵人坐驿马": guiren_zuo_yima(pillars),
        "伤官配印": shangguan_pei_yin(pillars),
        "财印并见": cai_yin_bingjian(pillars),
        "天干两比肩": tian_gan_liang_bijian(pillars),
    }


def qiyun_from_minutes(minutes):
    """三天折一年，一天折四个月，一个时辰折十天。按分钟算，余数舍去。

    4320 分钟 = 3 天 = 1 年；360 分钟 = 1 个月；12 分钟 = 1 天。
    """
    if minutes < 0:
        raise ValueError(minutes)
    years = int(minutes // 4320)
    rest = minutes % 4320
    months = int(rest // 360)
    rest = rest % 360
    days = int(rest // 12)
    return years, months, days
