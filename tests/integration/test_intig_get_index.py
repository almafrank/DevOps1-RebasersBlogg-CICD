import os

import pytest
from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app


#given .
@pytest.fixture(scope="module", autouse=True)
def client():
    os.environ["FEATURE_DDB"]="true"
    os.environ["AWS_ENDPOINT_URL"]="http://localhost:4566"
    os.environ["FEATURE_ADMIN"]="true"
    os.environ["ADMIN_PASSWORD"]="admin1234"
    os.environ["AWS_ACCESS_KEY_ID"]="test"
    os.environ["AWS_SECRET_ACCESS_KEY"]="test"

    app=create_app()
    yield TestClient(app)

def test_get_index(client):
    #when
    response = client.get("/")
    #then
    assert_that(response.status_code, equal_to(200))
    assert_that(response.text, contains_string("DevOps1"))