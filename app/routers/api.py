from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

router = APIRouter()

# TODO: implementera
@router.get("/health")
async def health():
  return JSONResponse(content={"status": "ok"}),200
  
