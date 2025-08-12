from hamcrest import assert_that, has_entries

from app.routers.api import health


def test_health_get():
    #when
    response =  health()

    #then
    assert_that(response, has_entries({"status": "ok"}))

