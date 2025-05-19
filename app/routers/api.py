from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

# TODO: implementera
@router.get("/health")
async def health():
  return JSONResponse(content={"status": "ok"}),200
  
