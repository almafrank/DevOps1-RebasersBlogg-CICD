from unittest.mock import AsyncMock, patch

from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app
from app.models import PostListItem


@patch("app.routers.web.get_dynamo_client")
@patch("app.routers.web.datetime")
def test_index_get(mock_datetime,mock_get_db):
    app = create_app()
    client = TestClient(app)
    #when

    mock_datetime.now.return_value.strftime.return_value = "2025-01-01 00:00:00"
    mock_db = AsyncMock()
    mock_db.list_posts.return_value = [PostListItem(id="test",title="test")]
    mock_get_db.return_value = mock_db

    #then
    response = client.get("/")
    print(response.text)
    assert_that(response.status_code, equal_to(200))
    assert_that(response.text, contains_string("test"))
    

