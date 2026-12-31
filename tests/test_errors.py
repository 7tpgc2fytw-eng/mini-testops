from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_unknown_path_returns_404():
    # 不存在的路径返回404
    response = client.get("/does-not-exist")
    assert response.status_code == 404