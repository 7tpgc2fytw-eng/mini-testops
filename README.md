# Mini project - Mini TestOps
First software project
## Target
做一个模拟通信设备的自动化测试小平台

## Timeline
### Day 1
project setup complete.
### Day 2 
#### Run
python3.10 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
uvicorn app.main:app --reload
Then open http://127.0.0.1:8000/health

### Day3
#### 当前进度
| Day | 内容 | 状态 |
|---|---|---|
| 1 | 项目骨架、Git 初始化 | 完成 |
| 2 | `GET /health`、uvicorn | 完成 |
| 3 | `GET /telemetry`、2 条自动化测试 | 完成 |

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