# app 是FastAPI应用，用来模拟一台待测设备
# 有两个查询接口：/health 和 /telemetry

from fastapi import FastAPI

app = FastAPI()

# 定义接口（路由）：URL与处理函数的对应关系

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/telemetry")
def telemetry():
    return {
        "device":"mock-device",
        "temperature":36.5,
        "frequency":2400.0,
        "voltage":12.0,
        "status":"ok",
        "checksum":"a1b2c3d4"
        # checksum -> 校验值，检查数据是否被改动
    }