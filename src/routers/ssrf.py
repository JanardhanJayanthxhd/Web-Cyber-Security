from urllib.parse import urlparse

import httpx
from fastapi import APIRouter, HTTPException


router = APIRouter(prefix="/ssrf", tags=["ssrf"])


@router.post("/preview")
def preview(url: str):
    try:
        response = httpx.get(url, timeout=1.0)
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Preview service unavailable")
    return {"status": response.status_code, "body": response.text[:500]}
