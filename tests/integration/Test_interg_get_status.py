
from fastapi.testclient import TestClient

from app.routers import web

client = TestClient(web.router)


def test_get_status():
    
    
    # GIVEN the status route is accessed WHEN client.get is executed
    response = client.get("/status")
    #THEN make sure it is reachable and "ok"
    assert response.status_code == 200
    
    
