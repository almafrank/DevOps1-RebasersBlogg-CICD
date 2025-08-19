from unittest.mock import MagicMock, patch

from hamcrest import assert_that, has_length

from app.storage.ddb import get_dynamo_client


@patch("app.storage.ddb.boto3.resource")
def test_list_posts(mocked_boto3_resource):
    mocked_items = [
        {"id":"1","title":"test"}
    ]

    mocked_table = MagicMock()
    mocked_table.scan.return_value = {"Items":mocked_items}

    mocked_dynamodb = MagicMock()
    mocked_dynamodb.Table.return_value = mocked_table
    mocked_boto3_resource.return_value = mocked_dynamodb

    client = get_dynamo_client()
    posts = client.list_posts()

    assert_that(posts,has_length(1))




