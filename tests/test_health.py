# 测试 GET /health 接口

from fastapi.testclient import TestClient
# TestClient 是 FastAPI 提供的测试客户端（类）

from app.main import app
# 从app包中的 main.py 导入 app 变量

client = TestClient(app)

def test_health():
    response = client.get("/health")
    # 发送GET请求，得到响应对象

    assert response.status_code == 200
    # 校验状态码：200表示请求成功
    assert response.json() == {"status":"ok"}
    # 把JSON响应解析成Python字典