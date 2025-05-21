from unittest.mock import patch

from hamcrest import assert_that, equal_to

from app.env import feature_admin_enabled, feature_ddb_enabled


#Testa att admin är inte åtkomlig
def test_feature_admin_is_not_enable():
    #When:
    with patch.dict("os.environ", {"FEATURE_ADMIN":"false"}):
    #Then: 
        assert_that(feature_admin_enabled(), equal_to(False))

#Testa att mockad databas inte är åtkomlig
def test_ddb_is_not_enable():
     #When:
     with patch.dict("os.environ", {"FEATURE_DDB":"false"}):
     #Then: 
        assert_that(feature_ddb_enabled(), equal_to(False))






    
