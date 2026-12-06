/* 与 structure.py 的 pattern_flags 同一套条件。浏览器里现算，不上传。 */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.BaziFlags = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const STEMS = "甲乙丙丁戊己庚辛壬癸";
  const BRANCHES = "子丑寅卯辰巳午未申酉戌亥";
  const TIANYI = {
    甲: "丑未", 戊: "丑未", 庚: "丑未",
    乙: "子申", 己: "子申",
    丙: "亥酉", 丁: "亥酉",
    辛: "寅午",
    壬: "卯巳", 癸: "卯巳"
  };
  const YIMA = {
    寅: "申", 午: "申", 戌: "申",
    亥: "巳", 卯: "巳", 未: "巳",
    申: "寅", 子: "寅", 辰: "寅",
    巳: "亥", 酉: "亥", 丑: "亥"
  };
  const TABLE = [
    ["比肩", "劫财"],
    ["食神", "伤官"],
    ["偏财", "正财"],
    ["七杀", "正官"],
    ["偏印", "正印"]
  ];

  function shishen(dayStem, other) {
    const dayIndex = STEMS.indexOf(dayStem);
    const otherIndex = STEMS.indexOf(other);
    if (dayIndex < 0 || otherIndex < 0) throw new Error(dayStem + other);
    const same = dayIndex % 2 === otherIndex % 2;
    const relation = (Math.floor(otherIndex / 2) - Math.floor(dayIndex / 2) + 5) % 5;
    return TABLE[relation][same ? 0 : 1];
  }

  function pillarOk(text) {
    return text.length === 2 && STEMS.indexOf(text[0]) >= 0 && BRANCHES.indexOf(text[1]) >= 0;
  }

  function exposedGods(pillars) {
    const day = pillars[2][0];
    return pillars.filter(function (_, index) { return index !== 2; }).map(function (pillar) {
      return shishen(day, pillar[0]);
    });
  }

  function guanshaMonthHour(pillars) {
    const day = pillars[2][0];
    const pair = [shishen(day, pillars[1][0]), shishen(day, pillars[3][0])];
    return pair.indexOf("正官") >= 0 && pair.indexOf("七杀") >= 0;
  }

  function yimaSeen(pillars, source) {
    const horses = source === "day"
      ? [YIMA[pillars[2][1]]]
      : [YIMA[pillars[0][1]], YIMA[pillars[2][1]]];
    return pillars.some(function (pillar) { return horses.indexOf(pillar[1]) >= 0; });
  }

  function patternFlags(pillars) {
    if (pillars.length !== 4 || pillars.some(function (pillar) { return !pillarOk(pillar); })) {
      throw new Error("pillar");
    }
    const gods = exposedGods(pillars);
    const dayStem = pillars[2][0];
    const dayBranch = pillars[2][1];
    const horse = YIMA[dayBranch];
    const yinDay = "乙丁己辛癸".indexOf(dayStem) >= 0;
    return {
      伤官见官: gods.indexOf("伤官") >= 0 && gods.indexOf("正官") >= 0,
      官杀混杂: gods.indexOf("正官") >= 0 && gods.indexOf("七杀") >= 0,
      贵人坐驿马: TIANYI[dayStem].indexOf(horse) >= 0 && pillars.some(function (pillar) {
        return pillar[1] === horse;
      }),
      伤官配印: yinDay && gods.indexOf("伤官") >= 0 && (gods.indexOf("正印") >= 0 || gods.indexOf("偏印") >= 0),
      财印并见: (gods.indexOf("正财") >= 0 || gods.indexOf("偏财") >= 0) && (gods.indexOf("正印") >= 0 || gods.indexOf("偏印") >= 0),
      天干两比肩: gods.filter(function (god) { return god === "比肩"; }).length >= 2
    };
  }

  return {
    patternFlags: patternFlags,
    pillarOk: pillarOk,
    exposedGods: exposedGods,
    guanshaMonthHour: guanshaMonthHour,
    yimaSeen: yimaSeen
  };
});
