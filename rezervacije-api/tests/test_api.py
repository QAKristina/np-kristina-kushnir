import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("payload,expected", [
    ({"noci": 5, "cijena_noci": 100, "popust": 0.1}, 450),
    ({"noci": 1, "cijena_noci": 100}, 100),
    ({"noci": 30, "cijena_noci": 100}, 3000),
    ({"noci": 2, "cijena_noci": 100, "popust": 1}, 0),
])
def test_cijena(payload: dict[str, float], expected: float) -> None:
    response = client.post("/cijena", json=payload)
    assert response.status_code == 200
    assert response.json()["iznos"] == pytest.approx(expected)


@pytest.mark.parametrize("changes", [
    {"noci": 0},
    {"cijena_noci": -100},
    {"popust": 1.5},
])
def test_neispravan_unos(changes: dict[str, object]) -> None:
    payload: dict[str, object] = {"noci": 2, "cijena_noci": 100}
    payload.update(changes)
    assert client.post("/cijena", json=payload).status_code == 422