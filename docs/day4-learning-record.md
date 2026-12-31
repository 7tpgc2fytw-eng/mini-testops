# Day 4 学习记录

## 基本信息

- 项目：Mini TestOps
- 学习日：Day 4
- 日期：2026-12-31
- 主题：5 条测试、未知路径 404、错误方法 405
- 验收：`python -m pytest` → `5 passed`
- 代码与测试提交：`9bd6439`、`02aae6f`（已 push）

## 我完成了什么

- 新建 `tests/test_errors.py`，加入未知路径 404 测试
- 给 `/telemetry` 增加字段类型测试
- 加入 `POST /health` → 405 测试
- 5 条测试全部通过
- 将测试说明补充到 README

## 问答

**Q1：`/does-not-exist` 没有定义函数，为什么也能请求？**

A：`client.get()` 只是发送 HTTP 请求，FastAPI 再去查路由表。`/does-not-exist` 没有登记路由，所以不会执行业务函数，框架直接返回 404。404 是 HTTP 响应，不是 Python 异常；TestClient 会正常返回 `response` 对象，因此可以用 `assert` 检查状态码。

**Q2：FastAPI 是路由器吗？`@app.get` 是把函数变成主机吗？**

A：FastAPI 不是网络路由器，而是 Web 应用框架和 HTTP 路由分发器。`@app.get("/health")` 只是登记“GET `/health` → `health()`”；函数不是主机，主机是运行进程的设备。`TestClient` 是同一 Python 进程里的测试客户端，不经过 uvicorn、TCP/IP 和 8000 端口；浏览器访问时才需要 uvicorn。校验由测试代码里的 `assert` 完成，pytest 负责执行和汇报结果。

**Q3：404 和 405 有什么区别？**

A：404 表示路径不存在；405 表示路径存在，但 HTTP 方法不对。例如 `GET /does-not-exist` → 404，`POST /health` → 405。

## 还没完全理解的地方

- FastAPI 的 Web 路由和网络路由器有什么区别
- TestClient、uvicorn、FastAPI app 在请求链路中的位置

这些问题已经记到看板的问答记录中，状态为“待复查”。以后理解进一步深入时，再回来修正这份记录。

## 下一步

Day 5：生成 `requirements.txt`，添加 GitHub Actions CI，完善 README 的快速开始和测试章节。