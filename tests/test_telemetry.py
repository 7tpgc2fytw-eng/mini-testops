# 获取假设备的telemetry状态 

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_telemetry():
    response = client.get("/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert set(data.keys()) == {
        "device",
        "temperature",
        "frequency",
        "voltage",
        "status",
        "checksum",
    }

# 检查状态数据是否正确
    assert data["device"] == "mock-device"
    assert data["temperature"] == 36.5
    assert data["frequency"] == 2400.0
    assert data["voltage"] == 12.0
    assert data["status"] == "ok"
    assert data["checksum"] == "a1b2c3d4"