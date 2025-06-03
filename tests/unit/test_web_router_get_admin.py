from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app


@patch("app.routers.web.feature_admin_enabled")
@patch("app.routers.web.get_dynamo_client")
def test_get_admin_route(mock_get_db,mock_admin_feature_enable):
    #Given: mockad version av åtkomlig admin och databas
    mock_admin_feature_enable.return_value=True
    mock_database=MagicMock()
    mock_database.list_posts.return_value=[{"title":"Admin Posts"}]
    mock_get_db.return_value=mock_database

    app=create_app() #Skapar Fast API-> ramverk för web api
    
    client=TestClient(app) # Skapar client för HTTP-anrop

    #When anropa client med routen admin
    respons_data=client.get("/admin")



    #Then: kontrollera stt status är 200 och att titel är Admin Site
    assert_that(respons_data.status_code,equal_to(200) )
    assert_that(respons_data.text, contains_string("Admin Posts"))


@patch("app.routers.web.feature_admin_enabled")
@patch("app.routers.web.get_dynamo_client")
def test_admin_is_disable(mock_get_db,mock_feature_enable):
    #Given: 
    mock_feature_enable.return_value=False

    mock_db=MagicMock()# hämtar post listan från databasen
    mock_db.list_posts.return_value=[{"title":"Admin Posts"}]
    mock_get_db.return_value=mock_db # mockad dbatabas

    app=create_app() #FAST API-> web api
    client=TestClient(app)
    #When:
    respons_data_client=client.get("/admin")

    #Then:
    assert_that(respons_data_client.status_code, equal_to(403))







   


