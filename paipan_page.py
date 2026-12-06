"""给本地 /paipan 用的页面。不依赖对方的断语。

在已经监听 5001 的程序里：

    from paipan_page import register
    register(app)

单独跑这一页：

    python paipan_page.py
"""

import html

from cover import chart_from_clock, hits


def render(chart):
    pillars = " ".join(chart["pillars"])
    other = " ".join(chart.get("other_pillars") or [])
    scores = " ".join(f"{name}{chart['scores'][name]}" for name in "木火土金水")
    counts = " ".join(f"{name}{chart['counts'][name]}" for name in "木火土金水")
    marks = "、".join(chart["marks"]) or "无"
    relations = []
    for name, items in chart["relations"].items():
        relations.append(name + " " + " ".join(items))
    relation_text = "；".join(relations) or "无"
    hit = " ".join(hits(chart)) or "无"
    gods = " ".join(chart["stem_gods"])
    branches = " ".join(chart["branch_gods"])
    life = " ".join(chart["changsheng"])
    nayin = " ".join(chart["nayin"])
    flags = " ".join(
        name + ("是" if on else "否") for name, on in chart["patterns"].items()
    )
    differ = ""
    if chart.get("other_pillars") and chart["other_pillars"] != chart["pillars"]:
        differ = f"<p>另一套换日：{html.escape(other)}</p>"
    lunar = chart.get("lunar_day_hour")
    lunar_line = ""
    if lunar and lunar != chart["pillars"][2:]:
        lunar_line = "<p>节气库给出的日时：" + html.escape(" ".join(lunar)) + "</p>"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <title>排盘超集</title>
  <style>
    body {{ font: 18px/1.6 "Songti SC", serif; margin: 32px auto; max-width: 760px; color: #241c14; background: #f3ecdf; }}
    h1 {{ font-size: 1.6rem; }}
    form {{ display: flex; flex-wrap: wrap; gap: 8px; align-items: end; margin: 12px 0 20px; }}
    label {{ display: grid; font-size: 0.85rem; color: #6d6256; }}
    input, select, button {{ font: inherit; padding: 4px 8px; }}
    .pillars {{ font-size: 1.4rem; letter-spacing: 0.08em; }}
  </style>
</head>
<body>
  <h1>排盘超集</h1>
  <form method="get" action="/paipan">
    <label>年 <input name="year" value="{chart['clock']['year']}" size="6"></label>
    <label>月 <input name="month" value="{chart['clock']['month']}" size="3"></label>
    <label>日 <input name="day" value="{chart['clock']['day']}" size="3"></label>
    <label>时 <input name="hour" value="{chart['clock']['hour']}" size="3"></label>
    <label>分 <input name="minute" value="{chart['clock']['minute']}" size="3"></label>
    <label>性别 <select name="gender"><option {'selected' if chart['clock']['male'] else ''}>男</option><option {'selected' if not chart['clock']['male'] else ''}>女</option></select></label>
    <button type="submit">排盘</button>
  </form>
  <p class="pillars">{html.escape(pillars)}</p>
  {differ}
  {lunar_line}
  <p>十神 {html.escape(gods)}</p>
  <p>地支 {html.escape(branches)}　长生 {html.escape(life)}</p>
  <p>纳音 {html.escape(nayin)}</p>
  <p>五行分数 {html.escape(scores)}</p>
  <p>五行计字 {html.escape(counts)}</p>
  <p>冲合刑害破 {html.escape(relation_text)}</p>
  <p>神煞 {html.escape(marks)}</p>
  <p>盘面 {html.escape(flags)}</p>
  <p>起例命中 {html.escape(hit)}</p>
</body>
</html>"""


def page_from_request(args):
    def num(name, default):
        try:
            return int(args.get(name, default))
        except (TypeError, ValueError):
            return default

    year = num("year", 1984)
    month = num("month", 11)
    day = num("day", 12)
    hour = num("hour", 14)
    minute = num("minute", 0)
    male = args.get("gender", "男") != "女"
    return render(chart_from_clock(year, month, day, hour, minute, male))


def register(app):
    """挂到现有的 Flask 或同类应用上。路径固定为 /paipan。"""

    def paipan():
        return page_from_request(app.request_args() if hasattr(app, "request_args") else _flask_args())

    if hasattr(app, "route"):
        app.route("/paipan", methods=["GET"])(paipan)
    return paipan


def _flask_args():
    from flask import request
    return request.args


def main():
    from flask import Flask, request

    app = Flask(__name__)

    @app.route("/paipan")
    def paipan():
        return page_from_request(request.args)

    app.run(host="127.0.0.1", port=5001, debug=False)


if __name__ == "__main__":
    main()
