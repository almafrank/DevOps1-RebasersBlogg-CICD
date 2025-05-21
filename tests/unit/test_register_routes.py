import pytest
import os
from unittest.mock import Mock, patch, call
from fastapi import FastAPI
from app.main import _register_routers
from hamcrest import assert_that, equal_to
from app.env import get_admin_password, feature_admin_enabled



@patch("app.main.web")
@patch("app.main.api")

#Testar att routerna fungerar korrekt
def test_register_routers_web_and_api_is_valid(mock_data_router_api, mock_data_router_web):
    # Given 
    # the mock version of api and web router 
    mock_api=Mock()
    mock_web=Mock()

    # sparar mockversionen av api rouern i mock_data_router_api 
    # och mockversion av web routern i mock_data_router_web.router
    mock_data_router_api.router =mock_api
    mock_data_router_web.router=mock_web

    # Mockad version av FAST API applikation(FAST API som 
    # innehåller endpoints som grupperar vägar i applikationen-en del av FAST API applikationen är API router 
    # den andra är web routern)
    app =Mock()

    #When: anropar funktionen "register_routers"
    _register_routers(app)

    #Then 
    # kontrollera att router anropas 2 gånger
    assert_that(app.include_router.call_count, equal_to(2))
    

    #kontrollerar att mockade api router version med prefix "/api/v1" och web router anropas
    expected_calls=[
        call(mock_api,prefix="/api/v1"),
        call(mock_web),
    ]

    # kontrollerar att mockade roterna anropas i  ordning
    app.include_router.assert_has_calls(expected_calls, any_order=False)

@patch("app.main.api")
@patch("app.main.web")

#Testar att applikation krachar om en av routerna inte fungerar  
def test_register_routers_creates_error_message_if_api_routers_missing(mock_data_api_router, mock_data_web_router):
    #When man tar bort api router
    del mock_data_api_router.router
    mock_data_web_router.router=Mock()

    app=Mock()

    
    #Then kontrollerar att ett error meddelande visas
    with pytest.raises(AttributeError, match="router"):
        _register_routers(app)



@patch("app.main.api")
@patch("app.main.web")

#Testar att applikation kraschar om båda routerna inte fungerar
def test_register_routers_creates_error_message_if_both_routers_missing(mock_data_api_router, mock_data_web_router):
    #When man tar bort web router
    del mock_data_api_router.router
    del mock_data_web_router.router

    app=Mock()

    
    #Then kontrollerar att ett error meddelande visas
    with pytest.raises(AttributeError, match="router"):
        _register_routers(app)

#Test getting the admin password(env.py)
def test_retreive_admin_password(monkeypatch):
    #When
    monkeypatch.setenv("ADMIN_PASSWORD","admin1234")
    #Then:
    assert_that(get_admin_password(), equal_to("admin1234"))



# Test not disable admin feature(env.py)
def test_feature_admin_enable_is_false(monkeypatch):
    #When:
    monkeypatch.setenv("FEATURE_ADMIN", "false")
    #Then:
    assert_that(feature_admin_enabled()is False)


#Test getting the wrong admin password(env.py)



