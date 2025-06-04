
from fastapi.testclient import TestClient 
from hamcrest import assert_that, contains_string, equal_to, is_



from app.routers import web

client = TestClient(web.router)


def test_get_status():
    
    
    
    response = client.get("/status")
    
    assert response.status_code == 200
    
    
