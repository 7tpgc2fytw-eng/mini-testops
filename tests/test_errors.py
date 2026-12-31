from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_unknown_path_returns_404():
    # 不存在的路径返回404
    response = client.get("/does-not-exist")
    assert response.status_code == 404

def test_health_rejects_post():
    # /health只支持GET，POST应该返回状态码405
    response = client.post("/health")
    assert response.status_code == 405