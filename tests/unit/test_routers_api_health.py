from hamcrest import assert_that, has_entries

from app.routers.api import health


async def test_health_get():
    #when
    response = await health()

    #then
    assert_that(response, has_entries({"status": "ok"}))

