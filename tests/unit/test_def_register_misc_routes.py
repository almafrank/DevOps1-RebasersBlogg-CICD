import pytest
import hamcrest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pathlib import Path
from unittest.mock import patch, MagicMock
import os
import shutil
import app.main

# Define a temporary content for robots.txt
MOCKED_ROBOTS_TXT_CONTENT = """
User-agent: *
Disallow: /admin/
Allow: /
Sitemap: https://example.com/sitemap.xml
"""

# Define a temporary path for the mocked robots.txt
TEMP_APP_DIR = Path("temp_app_for_test")
TEMP_STATIC_DIR_IN_APP = TEMP_APP_DIR / "static"
TEMP_ROBOTS_TXT_PATH_FOR_APP = TEMP_STATIC_DIR_IN_APP / "robots.txt"

@pytest.fixture(scope="module", autouse=True)
def simulated_robots_file():
    #Creates a temporary robots.txt file for testing
    
    #Create temporary directory for robots parent directory
    TEMP_STATIC_DIR_IN_APP.mkdir(parents=True, exist_ok=True)
    
    #Create content for temporary robots.txt file
    TEMP_ROBOTS_TXT_PATH_FOR_APP.write_text(MOCKED_ROBOTS_TXT_CONTENT.strip() + '\n', encoding="utf-8", newline = '\n')
    
    
    #Remove temporary files when test is done
    original_app_main_file = None
    try:
        if hasattr(app.main, '__file__'):
            
            original_app_main_file = app.main.__file__
            app.main.__file__ = str(TEMP_APP_DIR / "main.py")
            
        yield
        
    finally:
        if TEMP_APP_DIR.exists():
            shutil.rmtree(TEMP_APP_DIR)
        
        if original_app_main_file and hasattr(app.main, '__file__'):
            app.main.__file__ = original_app_main_file
    
  
    


def test_register_misc_routes():
    #Tests the /robots.txt endpoint route
    #Create a FastAPI app for each test(Isolation)
    app = FastAPI()
    
    
  
    from app.main import _register_misc_routes
    _register_misc_routes(app)
        
    client = TestClient(app)
    
    response = client.get("/robots.txt")
    
    assert response.status_code == 200
    assert response.headers["content-type"] == "text/plain; charset=utf-8"
    
    actual_content_normalized = response.text.replace('\r\n', '\n').strip()
    
    expected_content_normalized = MOCKED_ROBOTS_TXT_CONTENT.replace('\r\n', '\n').strip()
    
    
    
    print(f"\n--- Raw Response Text ---\n{repr(response.text)}")
    print(f"\n--- Normalized Actual Content ---\n{repr(actual_content_normalized)}")
    print(f"\n--- Normalized Expected Content ---\n{repr(expected_content_normalized)}")
    print(f"\n--- Are they exactly equal after normalization? {actual_content_normalized == expected_content_normalized}")
    
    assert actual_content_normalized == expected_content_normalized
    
    assert response.text.strip() == MOCKED_ROBOTS_TXT_CONTENT.strip()
    
    response_post = client.post("/robots.txt")
    assert response_post.status_code == 405
    assert "Allow" in response_post.headers
    assert response_post.headers["Allow"] == "GET"






    

