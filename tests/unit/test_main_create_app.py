from fastapi import FastAPI
from hamcrest import assert_that, instance_of

from app.main import create_app


def test_create_app_smoke():
    app = create_app()
    assert_that(app, instance_of(FastAPI))