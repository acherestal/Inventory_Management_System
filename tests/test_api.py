import pytest
from server.app import app


@pytest.fixture()
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


def test_get_inventory(client):
    res = client.get("/inventory")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_post_inventory(client):
    res = client.post("/inventory", json={"name": "Test Item", "price": 1.23, "stock": 5})
    assert res.status_code == 201
    data = res.get_json()
    assert data["name"] == "Test Item"
    assert "id" in data
