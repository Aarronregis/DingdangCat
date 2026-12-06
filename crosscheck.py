"""用两种都能执行的读法互相对打，把写宽和写窄的盘留出来。"""

import random

from structure import (
    JIAZI,
    STEMS,
    YIMA,
    exposed_gods,
    guansha_hunza,
    guansha_month_hour,
    shangguan_jian_guan,
    shishen,
    yima_seen,
)


def guansha_stem_split():
    """一万种天干组合。日干自己仍不算十神。每组都能配上合法的地支。"""
    both = wide_only = 0
    example = None
    for day in STEMS:
        for year in STEMS:
            for month in STEMS:
                for hour in STEMS:
                    pillars = [year + "子", month + "子", day + "子", hour + "子"]
                    wide = guansha_hunza(pillars)
                    narrow = guansha_month_hour(pillars)
                    if wide and narrow:
                        both += 1
                    elif wide:
                        wide_only += 1
                        if example is None:
                            example = [year, month, day, hour]
    return {"both": both, "wide_only": wide_only, "example_stems": example}


def yima_sample(n=8000, seed=7):
    """固定种子抽四柱。返回两种取马各命中多少，以及第一盘只有年支取马命中的例子。"""
    rng = random.Random(seed)
    day_only = year_or_day = year_only = 0
    example = None
    for _ in range(n):
        pillars = [JIAZI[rng.randrange(60)] for _ in range(4)]
        by_day = yima_seen(pillars, "day")
        by_either = yima_seen(pillars, "year_or_day")
        day_only += by_day
        year_or_day += by_either
        if by_either and not by_day:
            year_only += 1
            if example is None:
                example = pillars
    return {
        "n": n,
        "seed": seed,
        "day_only": day_only,
        "year_or_day": year_or_day,
        "year_only": year_only,
        "example": example,
    }


def benqi_makes_shangguan(pillars):
    """地支本气把伤官和正官凑齐，天干本身没有同时透出。"""
    if shangguan_jian_guan(pillars):
        return False
    day = pillars[2][0]
    gods = exposed_gods(pillars) + [shishen(day, pillar[1]) for pillar in pillars]
    return "伤官" in gods and "正官" in gods
