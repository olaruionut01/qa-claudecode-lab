from fastapi.testclient import TestClient

from taskflow.main import app


def test_health_returns_ok() -> None:
    # No "with" block: the lifespan does not run, so no database file is created.
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
