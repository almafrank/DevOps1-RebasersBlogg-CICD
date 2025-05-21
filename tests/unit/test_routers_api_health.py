from app.routers.api import health
from hamcrest import assert_that, has_entries, equal_to
import json

async def test_health_get():
    #when
    response,status_code = await health()
    data = json.loads(response.body.decode("utf-8"))

    #then
    assert_that(status_code, equal_to(200))
    assert_that(data, has_entries({"status": "ok"}))

