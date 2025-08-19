from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app


@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled")
@patch("app.routers.web.get_dynamo_client")
def test_admin_is_enable_and_can_delete_post(mock_db_data, mock_admin_feature_enable, mock_admin_password): 
    #Given:
    mock_db=MagicMock()
    mock_db.list_posts.return_value=[
        {"id":"1"},
        {"id":"2"},
        {"id":"3"}
    ]
    mock_db.get_post.return_value={"id":"1"}
    mock_db.delete_post.return_value=None
    mock_db_data.return_value=mock_db

    mock_admin_feature_enable.return_value=True
    mock_admin_password.return_value="admin1234"

    app=create_app() #Skapar Fast API-> ramverk för web api
    
    client=TestClient(app) # Skapar client för HTTP-anrop
    client.cookies.set("password","admin1234")

    #When anropa client med routen http: post /admin/delete"
    respons_data=client.post("/admin/delete", data={"post_id":"1","password":"admin1234"})
  
    #Then:kontrollera att den återvänder till homepage, kontrollera att den tar bort id
    assert_that(respons_data.url, equal_to("http://testserver/"))#återvänder till home page
    assert_that(mock_db.delete_post.called, equal_to(True))
   
   
@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled", return_value=False)
def test_admin_disabled(_mock_enabled, _mock_pwd):
    app = create_app()
    client = TestClient(app)
    respons_data = client.post("/admin/delete", data={"post_id":"1","password":"admin1234"})

    assert_that(respons_data.text,contains_string("avstängd"))
      




@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled")
@patch("app.routers.web.get_dynamo_client")
def test_admin_is_enable_but_wrong_pw(mock_db_data, mock_admin_feature_enable, mock_admin_password): 
    #Given:
    mock_db=MagicMock()
    mock_db.list_posts.return_value=[
        {"id":"1"},
        {"id":"2"},
        {"id":"3"}
    ]
    mock_db.get_post.return_value={"id":"1"}
    mock_db.delete_post.return_value=None
    mock_db_data.return_value=mock_db

    mock_admin_feature_enable.return_value=True
    mock_admin_password.return_value="admin1234"

    app=create_app() #Skapar Fast API-> ramverk för web api
    
    client=TestClient(app) # Skapar client för HTTP-anrop
    client.cookies.set("password","admin1234")

    #When anropa client med routen http: post /admin/delete"
    respons_data=client.post("/admin/delete", data={"post_id":"1","password":"admin12345"})

    assert_that(respons_data.text, contains_string("Fel lösenord"))


@patch("app.routers.web.get_admin_password", return_value="admin1234")
@patch("app.routers.web.feature_admin_enabled", return_value=True)
@patch("app.routers.web.get_dynamo_client")
def test_delete_post_with_raise_error(mock_db_data, _feature_enable, _admin_password): 

    #Given:
    app = create_app()
    client = TestClient(app,raise_server_exceptions=False)

    mock_db=MagicMock()
    mock_db.delete_post.side_effect = RuntimeError()
    mock_db_data.return_value=mock_db

    respons_data=client.post("/admin/delete", data={"post_id":"1","password":"admin1234"})



    assert_that(respons_data.text, contains_string("Internal Server Error"))






