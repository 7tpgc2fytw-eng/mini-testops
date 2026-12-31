from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_control_sets_temperature():
    response = client.post(
        "/control",
        json = {"command":"set_temperature","value":40.0},
    )
    assert response.status_code == 200
    assert client.get("/telemetry").json()["temperature"] == 40.0

    # 恢复初始值，避免影响其他测试
    reset_response = client.post(
        "/control",
        json={"command":"set_temperature","value":36.5},
    )
    assert reset_response.status_code == 200

def test_control_rejects_unknown_command():
    response = client.post(
        "/control",
        json={"command":"unknown","value":1.0},
    )
    assert response.status_code == 400