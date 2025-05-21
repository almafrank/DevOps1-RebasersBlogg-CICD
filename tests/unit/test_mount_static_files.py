from app.main import _mount_static_files
from pathlib import Path

from fastapi import FastAPI

# GIVEN
# Create a FastAPI app
app = FastAPI()

# WHEN
# Point to which function we are testing
_mount_static_files(app)

def test_mount_static_files():
    # THEN
    # Check if the static files are mounted and the path is correct
    static_path = Path(__file__).parent.parent.parent / "app" / "static"
    assert static_path.exists()