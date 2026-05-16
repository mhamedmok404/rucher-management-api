from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_all_ruchers():
    response = client.get("/ruchers")

    assert response.status_code == 200


def test_get_rucher_by_id():
    response = client.get("/ruchers/1")

    assert response.status_code == 200