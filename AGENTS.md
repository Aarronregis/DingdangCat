# 开发与测试

算法在 `structure.py`，用例在 `tests/test_structure.py`。运行依赖只在 `requirements.txt`（当前是 `lunar_python`）。对照口径见 `docs/对照办法.md`。

## 环境

安装脚本准备一个可重复执行的沙盒：

- Python 虚拟环境在 `/opt/dev-venv`
- `python3`、`pip`、`pytest` 指向这个环境
- Node.js 和 npm 在 PATH 上，供脚本使用
- 依赖清单存在就安装：`requirements.txt`、含 `[project]` 或 `[tool.poetry]` 的 `pyproject.toml`、`package.json`
- 清单不存在时安装仍然成功，已装的包保留

改了 `requirements.txt` 之后执行：

```bash
/opt/dev-venv/bin/pip install -r requirements.txt pytest
```

## 测试驱动

改算法或对照数据之前，先改 `tests/test_structure.py`。改完后在仓库根目录运行，直到两项都通过：

```bash
python3 -m pytest tests -q
python3 -m unittest tests.test_structure
```

失败时按 pytest 的输出修改，再跑。不要在还有失败用例时结束。边界要覆盖日柱锚点、立春换年、节令月，以及晚子时的子初和子正。

## 本地服务

端到端验证可以在 `127.0.0.1` 上启动临时进程，测完停掉。不要访问生产接口，不要把参考仓的规则正文抄进本仓库。

参考仓要复跑时，克隆在本仓库外面：`/agent/repos/liangxiangrun-bazi` 和 `/agent/repos/china-testing-bazi`。提交号写在 `docs/对照办法.md`。
