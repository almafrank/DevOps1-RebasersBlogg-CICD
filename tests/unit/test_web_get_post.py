from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app


@patch("app.routers.web.feature_admin_enabled")
@patch("app.routers.web.get_dynamo_client")
def test_get_post_id(mock_get_db,mock_admin_feature_enable):
    #Given: mockad version av åtkomlig admin och databas
    mock_admin_feature_enable.return_value=True
    mock_database=MagicMock()
    mock_database.get_post.return_value=[{"id":"1"}]
    mock_get_db.return_value=mock_database

    app=create_app() #Skapar Fast API-> ramverk för web api
    
    client=TestClient(app) # Skapar client för HTTP-anrop

    #When anropa client med routen admin
    respons_data=client.get("/posts/{post_id}")



    #Then: kontrollera stt status är 200 och att titel är Admin Site
    assert_that(respons_data.status_code,equal_to(200) )
    assert_that(respons_data.text, contains_string("Bild för blogginlägg"))