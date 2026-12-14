from app import add, app


def test_add():
    assert add(2, 3) == 5


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.get_json() == {"status": "ok"}
