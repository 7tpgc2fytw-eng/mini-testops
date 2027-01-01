# Mini project - Mini TestOps
First software project
## Target
做一个模拟通信设备的自动化测试小平台


## 快速开始

第一次拿到项目时，在终端执行：

```bash
git clone https://github.com/7tpgc2fytw-eng/mini-testops.git
cd mini-testops
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

然后打开：

- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/telemetry

## 测试

```bash
source .venv/bin/activate
python -m pytest
```

当前结果：`7 passed`。


## 当前进度
| Day | 内容 | 状态 |
|---|---|---|
| 1 | 项目骨架、Git 初始化 | 完成 |
| 2 | `GET /health`、uvicorn | 完成 |
| 3 | `GET /telemetry`、2 条自动化测试 | 完成 |
| 4 | 5条测试与负向测试 | 完成|
| 5 | requirements.txt、GitHub Actions CI | 完成 |
| 6 | POST /control 与输入校验、7 条测试 | 完成 |
| 7 | 第一周检查点、v0.1 标签 | 完成 |


> 注：下面的 Day 1–7 是学习过程记录，里面的测试数量是各天当时的状态；当前安装与测试以顶部“快速开始 / 测试”为准。
## Timeline
### Day 1
project setup complete.
### Day 2 
#### Run
```
python3.10 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000/health

### Day3

#### 接口
| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/health` | 健康检查 |
| GET | `/telemetry` | 返回模拟设备的遥测数据 |

`GET /health` 返回：

```json
{"status": "ok"}
```

`GET /telemetry` 返回：

```json
{
  "device": "mock-device",
  "temperature": 36.5,
  "frequency": 2400.0,
  "voltage": 12.0,
  "status": "ok",
  "checksum": "a1b2c3d4"
}
```

说明：`checksum` 目前是固定占位值，后续会实现根据数据计算。

#### 运行
在项目根目录执行：

```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

浏览器打开 http://127.0.0.1:8000/health 或 http://127.0.0.1:8000/telemetry。

第一次拿到项目时，先创建虚拟环境并安装依赖：

```bash
python3.10 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn pytest httpx
```

#### 测试

```bash
source .venv/bin/activate
python -m pytest
```

预期输出：`2 passed`。测试通过 `TestClient` 直接调用 FastAPI 应用，不需要先启动 uvicorn。

#### 项目结构

```text
app/
  __init__.py   # 包标记
  main.py       # FastAPI 应用和两个接口
tests/
  test_health.py
  test_telemetry.py
docs/
  day3-learning-record.md
```
#### 学习记录
- [Day 3 学习记录](docs/day3-learning-record.md)

#### 下一步

Day 4：把测试扩充到 5 条，加入未知路径 404、边界和负向测试，并补充测试说明。


### Day4：5 条测试与负向测试

Day 4 的目标是在已有的 `/health`、`/telemetry` 两个接口上，把自动化测试从 2 条扩充到 5 条。

#### 完成内容

- 新增 `tests/test_errors.py`
- 新增 3 条测试，覆盖未知路径、错误方法和字段类型
- 5 条测试全部通过

#### 当前 5 条测试

| 测试函数 | 验证内容 |
|---|---|
| `test_health` | `GET /health` 返回 200 和 `{"status": "ok"}` |
| `test_telemetry` | `GET /telemetry` 返回 200，字段集合和字段值正确 |
| `test_telemetry_field_types` | `/telemetry` 各字段类型正确 |
| `test_unknown_path_returns_404` | 未知路径返回 404 |
| `test_health_rejects_post` | `POST /health` 返回 405 |

#### 为什么这样测

- **404**：路径不存在，请求应该得到明确的“未找到”，而不是 200。
- **405**：路径存在但 HTTP 方法不对，例如 `/health` 只接受 GET。
- **字段类型测试**：除了检查字段值，还要确认返回的数据类型稳定。
- 当前接口没有输入参数，真正的输入边界测试等 Day 6 的 `POST /control`。

#### 运行测试

在项目根目录执行：

```bash
source .venv/bin/activate
python -m pytest
```

预期输出：

```text
5 passed
```

#### 相关文件

- `tests/test_health.py`
- `tests/test_telemetry.py`
- `tests/test_errors.py`
- [Day 4 学习记录](docs/day4-learning-record.md)

#### 下一步

Day 5：生成 `requirements.txt`，添加 GitHub Actions CI，完善 README 的快速开始和测试章节。

### Day 5：requirements 与 GitHub Actions CI

Day 5 的目标是让项目依赖可以复现安装，并在每次 push 时自动运行测试。

#### 完成内容

- 生成 `requirements.txt`，用 `pip freeze` 锁定当前环境的 24 个依赖版本
- 添加 `.github/workflows/ci.yml`
- GitHub Actions 在 push 和 pull_request 时自动运行
- 第一次 CI 运行成功：5 passed

#### 快速开始

在项目根目录执行：

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

然后打开 http://127.0.0.1:8000/health 或 http://127.0.0.1:8000/telemetry。

#### 测试

```bash
source .venv/bin/activate
python -m pytest
```

预期输出：`5 passed`。

测试使用 `TestClient`，不需要先启动 uvicorn。

#### GitHub Actions

- 配置文件：`.github/workflows/ci.yml`
- 触发：push、pull_request
- 环境：ubuntu-latest + Python 3.10
- 流程：checkout → setup-python → `pip install -r requirements.txt` → `python -m pytest`
- Actions 页面：https://github.com/7tpgc2fytw-eng/mini-testops/actions

#### 相关文件

- `requirements.txt`
- `.github/workflows/ci.yml`
- [Day 5 学习记录](docs/day5-learning-record.md)

#### 下一步

Day 6：添加 `POST /control` 和输入校验，写 2 条测试，README 增加 API 表。

### Day6：POST /control 与输入校验

Day 6 的目标是让模拟设备可以通过控制接口修改状态，并验证合法/非法输入。

#### 完成内容

- 新增 `POST /control`，接收 `{command, value}`
- `/telemetry` 改为从 `device_state` 读取状态
- 支持 `set_temperature`、`set_frequency`、`set_voltage`
- Pydantic 校验请求体；未知命令返回 400
- 新增 2 条测试，当前 `python -m pytest` 为 `7 passed`

#### API

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/health` | 健康检查 |
| GET | `/telemetry` | 读取设备当前状态 |
| POST | `/control` | 修改模拟设备状态 |

允许的控制命令：

| command | 修改字段 |
|---|---|
| `set_temperature` | `temperature` |
| `set_frequency` | `frequency` |
| `set_voltage` | `voltage` |

请求示例：

```json
{
  "command": "set_temperature",
  "value": 40.0
}
```

成功响应：

```json
{
  "status": "ok",
  "command": "set_temperature",
  "value": 40.0
}
```

#### 测试

```bash
source .venv/bin/activate
python -m pytest
```

当前结果：`7 passed`。

新增测试：

- `test_control_sets_temperature`：合法命令返回 200，并让 `/telemetry` 读到 40.0
- `test_control_rejects_unknown_command`：未知命令返回 400

#### 踩坑记录

- `test_control` 会修改共享的 `device_state`，测试结束后必须把温度恢复为 36.5。
- 恢复初始值的代码必须缩进在测试函数内部；否则它只会在模块导入时运行一次，导致后面的 `test_telemetry` 读到 40.0。
- 不要把 `test_telemetry` 的期望值 `36.5` 改成 `40.0`；那样只会掩盖测试之间的状态污染。
- 请求体字段名必须写成 `value`。如果拼成 `vlaue`，Pydantic 会返回 422，不会进入 `control()` 的 400 逻辑。
- 测试文件少一个 `def test_...` 就会少收集一条测试；写完要核对 `7 tests collected`。

#### 相关文件

- `app/main.py`
- `tests/test_control.py`
- `tests/test_telemetry.py`
- [Day 6 学习记录](docs/day6-learning-record.md)

#### 下一步

Day 7：第一周检查点，按 README 从零复现一遍，确认 7 passed 和 CI 绿色，打标签 `v0.1`。

### Day7：第一周检查点（v0.1）

#### 可复现性检查

- 在 `/tmp` 重新 clone GitHub 仓库
- 创建新的 `.venv`
- `python -m pip install -r requirements.txt`
- `python -m pytest` → `7 passed`
- GitHub Actions CI → Success

CI 和本地测试里的 2 个 warnings 来自 FastAPI / Starlette 依赖的弃用提示，不影响测试通过。

#### README 修正

- 顶部增加“快速开始”和“测试”
- 补充 `git clone` 命令
- 标注 Timeline 是历史学习记录
- 测试数更新到当前 `7 passed`

#### 本周学到什么

- Git 和 GitHub：add、commit、push、remote、冲突排查
- Python 虚拟环境和依赖管理：venv、pip、requirements.txt
- FastAPI：GET/POST、路由、状态码
- HTTP/JSON：请求、响应、状态码、JSON 与 Python 字典的转换
- pytest 和 TestClient：断言、测试收集、测试状态隔离
- Pydantic：请求模型、类型校验、400 和 422 的区别
- GitHub Actions：CI 工作流和绿色检查

#### 下周最大风险

1. Day 6 的 Pydantic、状态字典、函数/类、测试隔离还没有完全消化；如果直接进入 Day 8 fixture，可能会更吃力。
2. 当前测试共享 `device_state`，测试顺序变化可能互相影响；Day 8 必须用 fixture 管理状态。
3. 不要因为赶进度而跳过后面的复盘；概念没吃透，后面会越积越多。

#### 版本

- 标签：`v0.1`
- 当前测试：7 条
- CI：GitHub Actions

#### 相关文件

- `app/main.py`
- `tests/test_control.py`
- `docs/day7-learning-record.md`

#### 下一步

Day 8：pytest fixture 与设备状态隔离。

