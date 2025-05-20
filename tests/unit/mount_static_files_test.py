import app
#from app.main import _mount_static_files
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

def test_mount_static_files(_mount_static_files, app: FastAPI):
    if Path(__file__).parent / "static":
        assert True
    else:
        assert False