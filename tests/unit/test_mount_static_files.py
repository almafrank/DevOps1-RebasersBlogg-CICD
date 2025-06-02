from pathlib import Path

from fastapi import FastAPI

from app.main import _mount_static_files


def test_mount_static_files():
    # GIVEN
    # Create a FastAPI app
    app = FastAPI()

    # WHEN
    # Point to which function we are testing
    _mount_static_files(app)

    # THEN
    # Check if the static files are mounted and the path is correct
    static_path = Path(__file__).parent.parent.parent / "app" / "static"
    routes = [route.path for route in app.routes]
    assert "/static" in routes
    assert static_path.exists()
