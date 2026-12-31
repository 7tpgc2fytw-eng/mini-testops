# Day 6 学习记录：/control、Pydantic 与 Python 函数

## 基本信息

- 项目：Mini TestOps
- 学习日：Day 6
- 日期：2026-12-31
- 主题：POST /control、输入校验、状态管理、2 条测试
- 验收：`python -m pytest` → `7 passed`

## 我完成了什么

- 在 `app/main.py` 新增 `device_state`、`CONTROL_FIELDS`、`ControlCommand`、`POST /control`
- 让 `/telemetry` 从 `device_state` 读取温度、频率、电压
- 新增 `tests/test_control.py` 两条测试
- 修复测试状态污染、请求字段拼写和测试函数遗漏问题
- README 增加 Day 6 API 表和踩坑记录

## 问题一：`/control` 新代码是什么意思？

### 一次请求的完整流程

假设客户端发送：

```json
POST /control
{
  "command": "set_temperature",
  "value": 40.0
}
```

流程是：

```text
1. FastAPI 收到 POST /control 请求
2. 把 JSON 请求体交给 Pydantic，按 ControlCommand 模型校验
3. 校验通过后，创建 ControlCommand 对象 cmd
4. 调用 control(cmd)
5. CONTROL_FIELDS.get("set_temperature") 得到 "temperature"
6. device_state["temperature"] = 40.0
7. control() 返回一个字典，FastAPI 转成 JSON 响应，状态码 200
8. 后续 GET /telemetry 读取 device_state，返回 temperature=40.0
```

如果请求体缺字段或字段类型不对，Pydantic 会在进入 `control()` 之前直接返回 `422`。

如果请求体结构正确，但 `command` 不被允许，`control()` 会抛出 `HTTPException`，返回 `400`。

### device_state 是什么

```python
device_state = {
    "temperature": 36.5,
    "frequency": 2400.0,
    "voltage": 12.0
}
```

- 这是一个 Python 字典：`键 -> 值`。
- 它在 `app/main.py` 的模块顶层定义，所以是模块级变量。
- 它只保存在内存里；重启 uvicorn 或重新导入模块后会回到初始值。
- `/telemetry` 和 `/control` 都访问它，所以它可以让两个接口共享数据。
- 如果把它定义在 `telemetry()` 函数内部，每次请求都会创建一个新字典，`/control` 修改的数据就看不到。

为什么不用 `global` 也能修改它：

```python
device_state[field] = cmd.value
```
这里是在修改字典内部的值，不是把 `device_state` 这个名字重新绑定到一个新对象，所以不需要 `global`。

如果写成：

```python
device_state = {}
```
这会是在函数内部创建一个新的局部变量，而不是修改外面的 `device_state`；那才需要 `global`。

### CONTROL_FIELDS 是什么

```python
CONTROL_FIELDS = {
    "set_temperature": "temperature",
    "set_frequency": "frequency",
    "set_voltage": "voltage"
}
```

- 它是一个“命令到状态字段”的映射表。
- 只有写在这张表里的命令才被允许。
- `CONTROL_FIELDS.get(cmd.command)` 会返回对应的字段名；找不到就返回 `None`。
- 这相当于一个简单的白名单：不是客户端传什么字段就改什么字段。

### ControlCommand 和 Pydantic

```python
class ControlCommand(BaseModel):
    command: str
    value: float
```

- `ControlCommand` 是一个类，继承自 Pydantic 的 `BaseModel`。
- `command: str` 表示该字段应为字符串；`value: float` 表示该字段应为数字。
- Pydantic 负责把 JSON 请求体转换成 `ControlCommand` 对象，并检查字段是否齐全、类型是否正确。
- 如果缺少 `value`，或 `value` 不是数字，FastAPI 会自动返回 `422`。
- `cmd` 是创建出来的 `ControlCommand` 对象；Python 允许直接访问属性，所以用 `cmd.command` 和 `cmd.value`。
- `cmd.command` 不是字典取值 `cmd["command"]`，原因在于 `cmd` 是这个类的对象，不是字典。

### @app.post 是什么

```python
@app.post("/control")
def control(cmd: ControlCommand):
    ...
```

- `@app.post("/control")` 是装饰器，用来登记一条路由：收到 `POST /control` 请求时，调用下面的 `control()`。
- `@app.get` 和 `@app.post` 的区别是 HTTP 方法不同：
  - GET：主要用于读取；
  - POST：客户端可以在请求体里发送数据，用来创建或修改状态。
- 定义函数时，函数体不会执行；只有请求到达并匹配到这条路由时，FastAPI 才会调用 `control()`。
- FastAPI 看到参数标注是 `cmd: ControlCommand`，就知道要从请求体里读取 JSON，并构建这个类型的对象，作为 `cmd` 传入。
- 你没有手动调用 `control()`；是 FastAPI 调用的。

### control() 逐行说明

```python
def control(cmd: ControlCommand):
    field = CONTROL_FIELDS.get(cmd.command)
    if field is None:
        raise HTTPException(status_code=400, detail="unknown command")

    device_state[field] = cmd.value
    return {"status": "ok", "command": cmd.command, "value": cmd.value}
```

- `def control(cmd: ControlCommand):` 定义一个函数，接收一个 `ControlCommand` 对象。
- `field = CONTROL_FIELDS.get(cmd.command)`：把命令翻译成字段名；如果命令不存在，得到 `None`。
- `if field is None:`：判断字段是否不存在。
- `raise HTTPException(...)`：抛出 HTTP 异常。FastAPI 会把它变成 HTTP 响应，状态码是 400，内容是 `{"detail": "unknown command"}`。`raise` 会立刻中断函数，后面的代码不会执行。
- `device_state[field] = cmd.value`：把对应字段的值更新为新值。例如 `field="temperature"`，就更新 `device_state["temperature"]`。
- `return {...}`：正常返回 200 和 JSON 内容。

### HTTPException 和 400、422 的区别

- `422`：请求体结构不合法，由 Pydantic 在进入处理函数之前检测到，例如缺少 `value`、类型不对。
- `400`：请求体结构合法，但业务规则不接受，例如命令 `"unknown"` 不在 `CONTROL_FIELDS` 里，由 `control()` 里的 `HTTPException` 返回。
- 两者都是 4xx，客户端请求有错误；但产生的位置和含义不同。

### /telemetry 如何读到新值

`/telemetry` 现在返回：

```python
"temperature": device_state["temperature"],
"frequency": device_state["frequency"],
"voltage": device_state["voltage"],
```

因此 `/control` 修改 `device_state` 后，下一次请求 `/telemetry` 就会读到新值。

但状态是共享的：测试之间需要恢复初始值，否则前一个测试把 40.0 改掉后，后一个测试会看到 40.0。这就是测试隔离问题，Day 8 会用 fixture 来管理。

## 问题二：Python 函数的规律和法则

### 1. 定义函数和调用函数是两件事

```python
def health():
    return {"status": "ok"}
```

这只是定义了一个函数对象，函数体还没有运行。

```python
health()
```

加括号才是调用，才会执行函数体并拿到返回值。FastAPI 和 pytest 会在合适的时候调用这些函数。

### 2. 缩进决定函数体范围

```python
def test_control_sets_temperature():
    ...
```

冒号后面的缩进部分属于函数。第一个不缩进的非空行会结束函数。

这就是为什么 `reset_response = ...` 如果写在最左边，就不再属于函数，只在模块导入时执行一次，而不是每次测试后执行。

### 3. 参数放在括号里，是函数内部的局部变量

```python
def control(cmd: ControlCommand):
```

- `cmd` 是参数名。
- `cmd: ControlCommand` 是类型标注：说明这个参数应当是一个 `ControlCommand` 对象。
- Python 本身不会用这个标注强制检查类型；但 FastAPI 和 Pydantic 会用它来解析和校验请求体。
- 参数只在这个函数内部有效，出了函数就看不到。

参数还可以有默认值、通过关键字传参，例如：

```python
def greet(name, punctuation="!"):
    return "hello " + name + punctuation

greet("Tom")
greet("Tom", punctuation="?")
```

### 4. return 和 print 不一样

```python
return {"status": "ok"}
```

- `return` 会把值交还给调用者，并立即结束函数。
- 如果函数没有写 `return`，它默认返回 `None`。
- `print` 只是把内容打印到终端，不会把值返回给 FastAPI 或测试。
- `response.json()` 的返回值、`control()` 的返回值，都是通过 `return` 拿到的。

### 5. 函数可以访问外面的模块级变量

`device_state` 和 `CONTROL_FIELDS` 定义在函数外面，`telemetry()`、`control()` 都能读取它们。

因为它们是字典，函数可以通过 `device_state["temperature"]`、`device_state[field] = ...` 修改字典内容。

### 6. 函数是对象，装饰器接收函数

```python
@app.get("/health")
def health():
    ...
```

`@` 是装饰器语法。它可以理解成：把下面的函数交给 `app.get("/health")` 去登记。

- 装饰器在模块加载时执行，负责注册路由；
- `health()` 的函数体在请求到来时才执行。

### 7. 属性、方法、字典取值要分清

- `cmd.command`：对象的属性。
- `response.status_code`：对象的属性。
- `response.json()`：对象的方法，要加括号调用。
- `CONTROL_FIELDS.get(cmd.command)`：字典的方法。
- `device_state["temperature"]`：字典按键取值。
- `device_state[field] = cmd.value`：给字典的键赋值。

### 8. 类是模板，对象是实例

- `FastAPI` 是类，`app = FastAPI()` 创建出来的 `app` 是实例。
- `ControlCommand` 是类；FastAPI 根据请求体创建的 `cmd` 是实例。
- `BaseModel` 是父类，`ControlCommand` 继承它，从而获得校验能力。
- `HTTPException` 是类；`raise HTTPException(...)` 会抛出这个类的异常对象，FastAPI 负责把它转成 400 响应。

### 9. if、raise、return 控制函数走向

- `if field is None:` 根据条件分支；
- `raise` 表示出错，立刻中断；
- `return` 表示正常结束并返回值。

## 踩坑记录

- 测试文件一开始漏掉了一条 `def test_...`，导致 pytest 收集数量不对；补齐后确认 `7 tests collected`。
- 合法控制测试会把共享的 `device_state` 改成 40.0；恢复初始值的代码必须缩进在测试函数内部，否则只在导入时运行一次，导致 `test_telemetry` 失败：`assert 40.0 == 36.5`。
- 不要改 `test_telemetry` 的 36.5 期望值；修复点是测试隔离和状态恢复。
- 请求体字段拼错成 `vlaue` 时，Pydantic 返回 422，而不是 `control()` 里的 400；字段名必须写成 `value`。
- 测试函数名里的 `unkonwn` 应改成 `unknown`；函数名虽不影响运行，但应保持清晰。
- 检查测试时使用 `pytest --collect-only -q`，核对收集数量是否为 7。

## 下一步

Day 7：第一周检查点，按 README 从零复现，确认 7 passed 和 CI 绿色，打标签 `v0.1`。