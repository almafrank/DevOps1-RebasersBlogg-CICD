import os

import pytest
from fastapi.testclient import TestClient
from hamcrest import assert_that, contains_string, equal_to, is_not

from app.main import create_app
from app.storage.ddb import get_dynamo_client


@pytest.fixture(scope="module", autouse=True)

def set_environment_variables():
    
    #Miljövariabler för integrationstest
    os.environ["FEATURE_DDB"]="true"
    os.environ["AWS_ENDPOINT_URL"]="http://localhost:4566"
    os.environ["FEATURE_ADMIN"]="true"
    os.environ["ADMIN_PASSWORD"]="admin1234"
    os.environ["AWS_ACCESS_KEY_ID"]="test"
    os.environ["AWS_SECRET_ACCESS_KEY"]="test"
   
    yield
@pytest.fixture
def client():
    app=create_app()
    return TestClient(app)

def test_admin_is_enable_and_can_delete_a_blog_post(client):
    #Given: Skapar en ny blogg post
    admin_new_post={
        "password":"admin1234",
        "title":"Blog that will be deleted",
        "image_url":"https://example.com/image.jpg",
        "image_text":"My new image text"

    }


    #When: admin postar en ny blogg inlägg
    response_data=client.post("/admin/create",data=admin_new_post, follow_redirects=False)

    #Then: Kontrollerar olika statments:
    #Kontrollerar att den återvänder till homepage
    assert_that(response_data.url,equal_to("http://testserver/admin/create"))

    #Kontrollerar att blogg inlägget finns på start hemsida med respons 200 OK
    #Kontrollerar att titel på blogg är "Blog that will be deleted"
    list_blog=client.get("/")
    assert_that(list_blog.status_code,equal_to (200))
    assert_that(list_blog.text,contains_string("Blog that will be deleted"))

    #Kontrollerar att blogg inlägget finns i DynamoDb
    list_posts=get_dynamo_client().list_posts()
    created_blog_post=next((p for p in list_posts if p.title=="Blog that will be deleted"), None)
    assert_that(created_blog_post is not None)

    #Given: hämtar skapade blog posten med id
    blog_post_id=created_blog_post.id
    
    #hämtar borttagningsformulär med bloggpost id och admin lösenord
    delete_form={
        "password":"admin1234",
        "post_id":blog_post_id
    }
    
    #When: admin tar bort blogg inlägg id
    delete_respons_data=client.post("/admin/delete", data=delete_form,follow_redirects=False)

    #Then: Kontrollera olika statements:

    #Kontrollera att den återvänder till startsidan "/" med respons 302
    assert_that(delete_respons_data.status_code, equal_to(302))

    homepage_after_delete=client.get("/")
    #Kontrollera att status på start sidan är 200 OK
    assert_that(homepage_after_delete.status_code, equal_to(200))

    #Kontrollera att blogg inlägg med id är borta från start sidan
    assert_that(homepage_after_delete.text, is_not(contains_string(f"/posts/{blog_post_id}")))

    #Kontrollera att blod inlägg "Blog that will be deleted" är borttaget från dbatabasen.
    updated_list_posts=get_dynamo_client().list_posts()
    deleted_blog_post=next((p for p in updated_list_posts if p.id == blog_post_id),None)
    assert_that(deleted_blog_post ,equal_to (None))





    
    

