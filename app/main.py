# app实际上就是一个模拟待测设备，有两个可以查询的窗口：
# 一个是 /health，一个是 /telemetry
# 

from fastapi import FastAPI

app = FastAPI()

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
    }
# checksum = CRC，发送方按照公式计算短值，接收方重新计算，如果不一样说明数据不对