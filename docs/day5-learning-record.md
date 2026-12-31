# Day 5 学习记录

## 基本信息

- 项目：Mini TestOps
- 学习日：Day 5
- 日期：2026-12-31
- 主题：requirements.txt 与 GitHub Actions CI
- 验收：GitHub Actions 运行成功，`5 passed`
- 提交：`7bede9a`（requirements.txt + ci.yml）

## 我完成了什么

- 用 `python -m pip freeze > requirements.txt` 生成依赖清单（24 个包）
- 新增 `.github/workflows/ci.yml`
- push 后 GitHub Actions 自动运行，第一次运行成功（约 20 秒）
- README 增加 Day 5 的“快速开始”和“测试”小节
- 修正 Day 4 学习记录链接为 `docs/day4-learning-record.md`

## 问答 / 理解

**Q1：requirements.txt 是干什么的？为什么有 24 行？**

A：它列出项目依赖的包和版本。别人执行 `pip install -r requirements.txt` 就能安装。24 行里既有 fastapi、uvicorn、pytest、httpx 这些直接依赖，也有它们依赖的其他包。用 `pip freeze` 可以锁定当前环境的版本，方便复现。

**Q2：GitHub Actions / CI 是什么？**

A：CI 是持续集成。每次 push 或提 PR，GitHub 会在一台临时机器上按 workflow 重新安装依赖并运行测试。CI 通过说明从干净环境也能跑通。

**Q3：为什么在 CI 里写 `python -m pytest`，不直接写 `pytest`？**

A：`python -m pytest` 从项目根目录运行，项目根目录会在 Python 导入路径里，`from app.main import app` 才能正常找到 app。我们本地和 CI 都统一用这个命令。

**Q4：CI 页面的 Node.js 20 deprecated warning 是失败吗？**

A：不是。那次 CI 状态是 Success，pytest 也是 5 passed。这个提示来自 GitHub Actions 对 action 版本运行环境的弃用提醒（checkout@v4 / setup-python@v5），不影响测试；以后需要时再升级 action 版本。

## 还没完全理解的地方

- GitHub Actions 的 workflow 文件结构、job 和 step 的意义
- 以后升级 action 版本时需要注意什么

## 下一步

Day 6：`POST /control`、Pydantic 输入校验、2 条测试、README API 表。