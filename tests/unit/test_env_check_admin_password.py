

import pytest
from hamcrest import assert_that, equal_to
from app.env import get_admin_password



#Test getting the correct  admin password(env.py)
def test_retreive_admin_password(monkeypatch):
    #When
    monkeypatch.setenv("ADMIN_PASSWORD","admin1234")
    #Then:
    assert_that(get_admin_password(), equal_to("admin1234"))

