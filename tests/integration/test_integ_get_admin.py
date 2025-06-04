from fastapi.testclient import TestClient

from app.main import create_app


def test_get_admin():
    #Given
    app=create_app()
    client = TestClient(app)
    #When
    response = client.get("/admin")
    #Then
    assert response.status_code == 200
    assert "<title>Adminpanel" in response.text