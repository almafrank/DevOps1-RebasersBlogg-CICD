# app/routers/web.py
import subprocess
from datetime import datetime

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return templates.TemplateResponse(
        "index.html",
        { "request": request, "timestamp": now }
    )

@router.get("/status", response_class=HTMLResponse)
async def status(request: Request):
  
  
  #Hämta commit hash

  #Köra git-rev-parse HEAD i terminalen
  #returnerar commit hash, commit id: abv345
  #konvertera byte till string med decode
  #tar bort radslut
  commit_id_hash=subprocess.check_output(
     ["git", "rev-parse", "HEAD"]
  ).decode("utf-8").strip()

  #Kollar och visar efter uncommited changes
  #visar ändrade/nya eller flyttade filer, dvs uncommited
  uncommitted_changes=subprocess.check_output(
     ["git", "status", "--porcelain"]
  ).decode("utf-8").strip()

  if uncommitted_changes:
     commit_id_hash += "(uncommitted changes)"
  #rendera HTML page
  return templates.TemplateResponse(
     "status.html",{"request":request, "commit_hash":commit_id_hash}
  )

  
