from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app


@patch("app.routers.web.get_dynamo_client")
@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled")
def test_create_post_from_form(mock_feature_admin,mock_get_admin_password,mock_get_db):
    #given
    app = create_app()
    client = TestClient(app)
    mock_db = AsyncMock()
    mock_get_db.return_value = mock_db
    mock_feature_admin.return_value = True
    mock_get_admin_password.return_value = "admin1234"

    data = {
        "password":"admin1234",
        "title":"test title",
        "image_url":"test url",
        "image_text":"test text"
    }

    #when
    response = client.post("/admin/create", data=data)
    
    #then
    assert_that(response.url,equal_to("http://testserver/"))


@patch("app.routers.web.get_dynamo_client")
@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled")
def test_create_post_from_not_form(mock_feature_admin,mock_get_admin_password,mock_get_db):

    #given
    app = create_app()
    client = TestClient(app)
    mock_db = AsyncMock()
    mock_get_db.return_value = mock_db
    mock_feature_admin.return_value = False
    mock_get_admin_password.return_value = "admin1234"

    data = {
        "password":"admin1234",
        "title":"test title",
        "image_url":"test url",
        "image_text":"test text"
    }

    #when
    response = client.post("/admin/create", data=data)
    #then
    assert_that(response.status_code,equal_to(403))


@patch("app.routers.web.get_dynamo_client")
@patch("app.routers.web.get_admin_password")
@patch("app.routers.web.feature_admin_enabled")
def test_create_post_from_not_password(mock_feature_admin,mock_get_admin_password,mock_get_db):
    #given
    app = create_app()
    client = TestClient(app)
    mock_db = AsyncMock()
    mock_get_db.return_value = mock_db
    mock_feature_admin.return_value = True
    mock_get_admin_password.return_value = "blabla"

    data = {
        "password":"admin1234",
        "title":"test title",
        "image_url":"test url",
        "image_text":"test text"
    }
    #when
    response = client.post("/admin/create", data=data)
    #then
    assert_that(response.text, contains_string("Fel lösenord"))