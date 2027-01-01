# FastAPI是Web框架
# app 是FastAPI应用对象，用来模拟一台待测设备，所有的路由和配置都在这个对象上进行
# 查询接口：/health, /telemetry, /control
# /control 可以修改字典，/telemetry 则是从字典读取数据

from fastapi import FastAPI, HTTPException
# HTTPException是异常类，用来返回HTTP错误码

from pydantic import BaseModel
# Pydantic是一个数据验证和设置管理的库，BaseModel是它的基类，用来定义数据模型

app = FastAPI()

device_state = {
    "temperature":36.5,
    "frequency":2400.0,
    "voltage":12.0
}
# 字典，设备当前的可变状态（只保存在内存，重启会返回初始值）

CONTROL_FIELDS = {
    "set_temperature":"temperature",
    "set_frequency":"frequency",
    "set_voltage":"voltage"
}
# 字典，定义数据模型类，用于接收控制命令的请求体；命令白名单，只有这里面的命令可以被执行

class ControlCommand(BaseModel):
    command:str
    value:float
# ControlCommand是一个数据模型类，继承自BaseModel，表示控制命令的数据结构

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
    # cmd是参数名，cmd:ControlCommand是类型标注，说明cmd是一个ControlCommand对象
    field = CONTROL_FIELDS.get(cmd.command)
    # CONTROL_FIELDS.get(cmd.command)根据cmd.command获取对应的字段名，如果不存在则返回None
    if field is None:
        raise HTTPException(status_code=400,detail="unknown command")

    device_state[field] = cmd.value
    return {"status":"ok","command":cmd.command,"value":cmd.value}