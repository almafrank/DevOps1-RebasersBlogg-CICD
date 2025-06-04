import os

import pytest
from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to

from app.main import create_app
from app.storage.ddb import get_dynamo_client


@pytest.fixture(scope="module", autouse=True)

def set_environment_variables():
    #original_enviroment={
    #    "FEATURE_DDB_ENABLED":os.environ.get("FEATURE_DDB_ENABLED"),
    #    "AWS_ENDPOINT_URL":os.environ.get("AWS_ENDPOINT_URL"),
    #    "ADMIN_PASSWORD":os.environ.get("ADMIN_PASSWORD"),
    #    "FEATURE_ADMIN":os.environ.get("FEATURE_ADMIN"),
    #    "AWS_ACCESS_KEY_ID":os.environ.get("AWS_ACCESS_KEY_ID"),
    #    "AWS_SECRET_ACCESS_KEY":os.environ.get("AWS_SECRET_ACCESS_KEY"),
    #}
    #Miljövariabler för integrationstestet
    os.environ["FEATURE_DDB"]="true"
    os.environ["AWS_ENDPOINT_URL"]="http://localhost:4566"
    os.environ["FEATURE_ADMIN"]="true"
    os.environ["ADMIN_PASSWORD"]="admin1234"
    os.environ["AWS_ACCESS_KEY_ID"]="test"
    os.environ["AWS_SECRET_ACCESS_KEY"]="test"
    #tas bort
    yield
@pytest.fixture
def client():
    app=create_app()
    return TestClient(app)


def test_admin_post_new_blog_content_MyNewBlog(client):
    #Given: Skapar en ny blogg post
    new_post={
        "password":"admin1234",
        "title":"My new Blog",
        "image_url":"https://example.com/image.jpg",
        "image_text":"My new image text"

    }
    #When: admin postar en ny blogg inlägg
    response=client.post("/admin/create",data=new_post, follow_redirects=False)
    #Then: kontrollerar att den återvänder till homepage
    assert_that(response.url,equal_to("http://testserver/admin/create"))

    #Kontrollerar att blogg inlägget finns på homepage
    #Kontrollerar att titel innehåller text"My new Blog"
    list_blog=client.get("/")
    assert_that(list_blog.status_code,equal_to (200))
    assert_that(list_blog.text,contains_string("My new Blog"))

    #Kontrollerar att blogg inlägget finns i DynamoDb
    list_posts=get_dynamo_client().list_posts()
    created_blog_post_title=next((p for p in list_posts if p.title=="My new Blog"), None)
    assert_that(created_blog_post_title is not None)


def test_posting_new_blog_with_invalid_admin_password(client):
     #Given: Skapar en ny blogg post med fel lösenord
    new_post={
        "password":"wrongpassword",
        "title":"Invalid Blog Post",
        "image_url":"https://example.com/image.jpg",
        "image_text":"no text"

    }
    #When: admin postar en ny blogg inlägg med fel lösenord
    response=client.post("/admin/create", data=new_post)
    #Then: Kontrollera att det får status 200, kontrollera att det ger felmeddelande "Fel lösenord"
    assert_that(response.status_code,equal_to(200))
    assert_that(response.text,contains_string("Fel lösenord"))