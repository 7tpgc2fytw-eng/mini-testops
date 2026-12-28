from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return{"status":"ok"}

@app.get("/telemetry")
def telemetry():
    return{
        "device":"mock-device",
        "temperature":36.5,
        "frequency":2400.0,
        "voltage":12.0,
        "status":"ok",
        "checksum":"a1b2c3d4",
    }