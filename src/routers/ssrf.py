from urllib.parse import urlparse

import httpx
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/ssrf", tags=["ssrf"])


@router.post("/preview")
def preview(url: str):
    parsed = urlparse(url)
    if parsed.scheme != "http" or parsed.hostname != "127.0.0.1":
        raise HTTPException(
            status_code=400, detail="Only local HTTP preview URLs are allowed"
        )
    if parsed.port is None or parsed.port < 1024:
        raise HTTPException(status_code=400, detail="Invalid local preview port")
    if parsed.path not in {"", "/"}:
        raise HTTPException(
            status_code=400, detail="Only the local preview root is allowed"
        )

    try:
        response = httpx.get(url, timeout=1.0)
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Preview service unavailable")
    return {"status": response.status_code, "body": response.text[:500]}
