"""Pruebas base para los endpoints de salud y metadatos."""

import pytest
from fastapi.testclient import TestClient

from app import __version__
from app.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version_returns_expected_metadata() -> None:
    response = client.get("/version")
    assert response.status_code == 200
    payload = response.json()
    assert payload["version"] == __version__
    assert payload["service"] == "py-skeleton"
    assert payload["environment"] == "development"


def test_version_respects_environment_variables(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SERVICE_NAME", "mi-servicio-custom")
    monkeypatch.setenv("APP_ENV", "staging")

    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {
        "service": "mi-servicio-custom",
        "version": __version__,
        "environment": "staging",
    }
