from unittest.mock import patch

from hamcrest import assert_that

from app.env import get_admin_password


#Test getting the correct  admin password(env.py)
def test_correct_admin_password():
    with patch.dict("os.environ", {"ADMIN_PASSWORD":"admin1234"}):
        assert_that(get_admin_password()=="admin1234")