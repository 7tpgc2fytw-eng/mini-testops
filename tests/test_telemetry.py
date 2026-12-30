# 测试 GET /telemetry

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_telemetry():
    response = client.get("/telemetry")
    assert response.status_code == 200
    data = response.json() # response.json() 返回python dict，能够按键取值
    # 使用response.json则是“方法本身”，不是数据

    # 校验字段集合：不能多也不能少
    assert set(data.keys()) == {
        "device",
        "temperature",
        "frequency",
        "voltage",
        "status",
        "checksum",
    }

    # 校验各字段的值
    assert data["device"] == "mock-device"
    assert data["temperature"] == 36.5
    assert data["frequency"] == 2400.0
    assert data["voltage"] == 12.0
    assert data["status"] == "ok"
    assert data["checksum"] == "a1b2c3d4"