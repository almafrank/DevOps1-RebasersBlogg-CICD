import pytest
from app.main import _mount_static_files
from pathlib import Path

from fastapi import FastAPI

app = FastAPI()

_mount_static_files(app)

def test_mount_static_files():
    static_path = Path(__file__).parent.parent.parent / "app" / "static"
    assert static_path.exists()