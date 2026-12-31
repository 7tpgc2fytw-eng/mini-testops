# app 是FastAPI应用，用来模拟一台待测设备
# 查询接口：/health, /telemetry, /control
# /control 可以修改字典，/telemetry 则是从字典读取数据

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# pydantic是一个数据校验工具，FastAPI会用来检查请求体

app = FastAPI()

# 设备当前的可变状态（只保存在内存，重启会返回初始值）
device_state = {
    "temperature":36.5,
    "frequency":2400.0,
    "voltage":12.0
}

# 控制命令 -> 要修改的状态字段
CONTROL_FIELDS = {
    "set_temperature":"temperature",
    "set_frequency":"frequency",
    "set_voltage":"voltage"
}

class ControlCommand(BaseModel):
    command:str
    value:float

# 定义接口（路由）：URL与处理函数的对应关系
@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/telemetry")
def telemetry():
    return {
        "device":"mock-device",
        "temperature":device_state["temperature"],
        "frequency":device_state["frequency"],
        "voltage":device_state["voltage"],
        "status":"ok",
        "checksum":"a1b2c3d4"
        # checksum -> 校验值，检查数据是否被改动
    }

@app.post("/control")
def control(cmd:ControlCommand):
    field = CONTROL_FIELDS.get(cmd.command)
    if field is None:
        raise HTTPException(status_code=400,detail="unknown command")

    device_state[field] = cmd.value
    return {"status":"ok","command":cmd.command,"value":cmd.value}