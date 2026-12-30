# Day 3 学习记录：/telemetry、pytest 与我的理解

## 基本信息

- 项目：Mini TestOps
- 学习日：Day 3
- 核心交付：`GET /telemetry` + 2 条自动化测试
- 核心验收：`python -m pytest` → `2 passed`（2026-12-28 达成）
- 时间说明：Day 3 分两段完成，中间有约 3 天 17 小时空档。

## 时间线

| 时间 | 我做了什么 |
|---|---|
| 2026-12-24 晚 | 安装 pytest 9.2.0 / httpx 0.29.0；尝试连接 GitHub，遇到 remote 写错和网络超时；暂停 |
| 2026-12-28 16:58–18:15 | 修好 remote、配置 Git 代理并 push；完成 `/telemetry`、两个测试、commit `0c6945c` |
| 2026-12-28 20:57 | 补充中文注释，commit `baedabd` |
| 2026-12-30 | 复盘疑问；把 temperature 从 36.5 改成 40.0，观察测试失败 |

## 我完成了什么

1. 安装 pytest、httpx。
2. 在 `app/main.py` 新增 `GET /telemetry`，返回 6 个模拟字段。
3. 新建 `tests/test_health.py` 和 `tests/test_telemetry.py`。
4. 用 `python -m pytest` 跑到 `2 passed`。
5. 解决 GitHub 远端问题（`github.con`、网络超时）并 push。
6. 给代码添加解释性注释；检查出部分注释不准确，待修正。
7. 完成温度实验：测试能发现实际值和期望值不一致。

## 我的疑问与现在的理解

| 疑问 | 关键理解 |
|---|---|
| `@app.get("/health")` 是什么？ | 装饰器，把 GET `/health` 登记到下面的 `health()`；请求来时才执行，不是发请求。 |
| `__init__.py` 是什么？ | 包标记文件；`app` 需要，`tests` 不需要（pytest 直接发现测试）。 |
| `TestClient` 是函数吗？ | 是类；`TestClient(app)` 创建测试客户端；测试不需要 uvicorn。 |
| `client.get` 和 `app.get`？ | `client.get` 发请求；`app.get` 登记路由。 |
| 为什么是 `127.0.0.1:8000`？ | 本机回环地址 + uvicorn 默认端口；测试不经过端口。 |
| JSON 和 Markdown？ | JSON 是结构化数据格式；Markdown 是文档格式；都不是编程语言。 |
| `git -a` / `-m` / 黑屏？ | `-a` 暂存已跟踪修改；`-m` 写提交说明；不加 `-m` 会打开 Vim，`:q!` 取消，`:wq` 保存并完成。 |
| 为什么可以直接使用 `response.status_code`不需要定义？ | 因为`response`这个对象是通过`client.get("/health")`调用后返回的，返回值是一个HTTP响应对象（TestClient底层使用httpx.Response），这个对象自带很多属性或者方法：`response.status_code` 状态码；`response.headers`响应头；`response.text`响应体原文（字符串）；`response.json()`把响应体解析成Python对象。所以不需要定义，这个是对象所属的类提供的属性。|
| 状态码 | 不是所有的响应都默认200.正常的`GET` `FastAPI`都默认**200**；路径不存在通常返回**404**；请求数据校验失败范围**422**；服务内部异常返回**500**。 |
| 项目和 AI 的关系？ | 模拟设备 → pytest → 结果/日志 → 分析/报告/看板 → 可选 LLM 摘要与评测；AI 是辅助，不是核心。 |

## 温度实验（2026-12-30）

- 操作：把 `app/main.py` 的 `temperature` 从 `36.5` 改成 `40.0`。
- 运行：`python -m pytest`。
- 实际结果：`tests/test_telemetry.py:23` 断言失败，输出 `assert 40.0 == 36.5`，结果 `1 failed, 1 passed`。
- 角色：
  - 被测方：`app/main.py` 的 `/telemetry`，实际返回 `40.0`；
  - 测试方：`tests/test_telemetry.py` + `TestClient` 发请求，`pytest` 运行并汇报；
  - 校验方：`assert data["temperature"] == 36.5` 中的期望值 `36.5`。
- 结论：测试能发现实际数据和期望不一致；`test_health` 不受影响，所以仍然通过。
- 恢复：把 `temperature` 改回 `36.5`，重新运行，预期回到 `2 passed`。

## 容易写错的点

- `response.json()` 是把 JSON 文本解析成 Python 字典，不是把字典转成 JSON 文本。
- `@app.get(...)` 是登记路由；`client.get(...)` 才是发请求。
- `__init__.py` 是包标记，不负责“实现 import”。
- `checksum` 目前是固定占位值，不是实际计算出来的 CRC。

## 下一步

Day 4：为 `/health` 和 `/telemetry` 增加正常、边界、负向测试，凑到 5 条；加未知路径 404 测试；把测试命令写入 README；提交 commit。