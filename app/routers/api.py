from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse

router = APIRouter()

@router.get("/health")
async def health():
  return JSONResponse(content={"status": "ok"}),200
  # TODO: implementera
