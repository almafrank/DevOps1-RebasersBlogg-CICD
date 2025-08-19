from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app
from app.models import PostListItem


@patch("app.routers.web.get_dynamo_client")
@patch("app.routers.web.datetime")
def test_index_get(mock_datetime,mock_get_db):
    #given
    app = create_app()
    client = TestClient(app)

    mock_datetime.now.return_value.strftime.return_value = "2025-01-01 00:00:00"
    mock_db = MagicMock()
    mock_db.list_posts.return_value = [PostListItem(id="test",title="test")]
    mock_get_db.return_value = mock_db

    #when
    response = client.get("/")

    #then
    assert_that(response.status_code, equal_to(200))
    assert_that(response.text, contains_string("test"))




    

@patch("app.routers.web.get_dynamo_client")
def test_index_get_not(mock_get_db):

    #given
    app = create_app()
    client = TestClient(app,raise_server_exceptions=False)

    mock_db = MagicMock()
    mock_db.list_posts.side_effect = RuntimeError()
    mock_get_db.return_value = mock_db

    response = client.get("/")

    assert_that(response.text, contains_string("Internal Server Error"))