
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_obracun_bez_popusta():
    response = client.post(
        "/cijena",
        json={"noci": 2, "cijena_noci": 100, "popust": 0},
    )

    assert response.status_code == 200
    assert response.json() == {"iznos": 200.0}


def test_obracun_sa_popustom():
    response = client.post(
        "/cijena",
        json={"noci": 3, "cijena_noci": 100, "popust": 0.1},
    )

    assert response.status_code == 200
    assert response.json() == {"iznos": 270.0}


def test_minimalan_broj_noci():
    response = client.post(
        "/cijena",
        json={"noci": 1, "cijena_noci": 100, "popust": 0},
    )

    assert response.status_code == 200
    assert response.json() == {"iznos": 100.0}


def test_maksimalan_broj_noci():
    response = client.post(
        "/cijena",
        json={"noci": 30, "cijena_noci": 100, "popust": 0},
    )

    assert response.status_code == 200
    assert response.json() == {"iznos": 3000.0}


def test_nula_noci_nije_dozvoljena():
    response = client.post(
        "/cijena",
        json={"noci": 0, "cijena_noci": 100, "popust": 0},
    )

    assert response.status_code == 422


def test_negativna_cijena_nije_dozvoljena():
    response = client.post(
        "/cijena",
        json={"noci": 2, "cijena_noci": -100, "popust": 0},
    )

    assert response.status_code == 422


def test_popust_veci_od_100_posto_nije_dozvoljen():
    response = client.post(
        "/cijena",
        json={"noci": 2, "cijena_noci": 100, "popust": 1.1},
    )

    assert response.status_code == 422
