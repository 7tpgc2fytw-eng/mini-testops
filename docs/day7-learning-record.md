# Day 7 学习记录：第一周检查点

## 基本信息

- 项目：Mini TestOps
- 学习日：Day 7
- 日期：2027-01-01
- 主题：第一周检查点、README 可复现性、v0.1
- 验收：干净克隆后 `python -m pytest` → `7 passed`；CI Success
- 测试数：7 条（计划写 8 条左右；当前 7 条，Day 8 继续增加）

## 我完成了什么

- 在 `/tmp` 干净克隆 GitHub 仓库
- 新建虚拟环境，按 `requirements.txt` 安装依赖
- 确认 `7 passed`
- 检查 README，发现并修复：
  - 缺少 `git clone`
  - 快速开始不够显眼
  - 历史测试数量容易被误认为当前状态
- 给项目打标签：`v0.1`

## 本周学到什么

- Git：init、add、commit、push、remote、tag
- 虚拟环境与依赖：`.venv`、`pip`、`requirements.txt`
- FastAPI：GET/POST、路由、HTTP 状态码、JSON
- 测试：pytest、TestClient、assert、测试收集、测试隔离
- Pydantic：请求体模型、类型校验、400 与 422
- GitHub Actions：push 自动跑测试
- 调试与记录：踩坑、回归、复盘

## 下周最大风险

- Day 6 的代码和 Python 函数/类还没有完全消化，需要先整理问题再进入 Day 8。
- 当前测试共享 `device_state`，测试顺序可能影响结果；Day 8 的 fixture 必须解决。
- 赶进度容易积累“会复制但不会解释”的问题；后面的功能会越来越难。

## 关于 Day 6 的待解答问题

已在看板“问答记录”中记录，等 Day 7 结束后整理+逐条解释。

## 下一步

Day 8：pytest fixture、conftest，以及用 fixture 管理测试状态。