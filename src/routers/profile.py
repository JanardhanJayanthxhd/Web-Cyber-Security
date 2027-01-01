from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, UploadFile
from pydantic import BaseModel
from sqlalchemy.orm import Session
from src import models
from src.database import get_db
from src.security import current_user

router = APIRouter(prefix="/profile", tags=["profile"])
UPLOAD_ROOT = Path("./data/uploads").resolve()
ALLOWED_TYPES = {
    "image/png": (b"\x89PNG\r\n\x1a\n", ".png"),
    "image/jpeg": (b"\xff\xd8\xff", ".jpg"),
}
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}
MAX_UPLOAD_BYTES = 1_000_000


class ProfileUpdate(BaseModel):
    display_name: str


@router.get("")
def get_profile(user: models.User = Depends(current_user)):
    return {"id": user.id, "username": user.username, "display_name": user.display_name}


@router.patch("")
def update_profile(
    payload: ProfileUpdate,
    user: models.User = Depends(current_user),
    db: Session = Depends(get_db),
):
    user.display_name = payload.display_name[:120]
    db.commit()
    return {"status": "updated"}


@router.post("/picture")
def upload_picture(
    file: UploadFile,
    user: models.User = Depends(current_user),
):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400, detail="Only PNG and JPEG uploads are allowed"
        )

    if file.filename and Path(file.filename).suffix.lower() not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400, detail="Only supports .png, .jpg, or .jpeg files"
        )

    # Read at most MAX_UPLOAD_BYTES so oversized uploads cannot exhaust memory.
    content = file.file.read(MAX_UPLOAD_BYTES)
    if len(content) >= MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=400, detail="Image size must be lesser than 1MB"
        )

    # Verify the actual file signature (magic bytes) matches the declared MIME type.
    expected_signature, safe_ext = ALLOWED_TYPES[file.content_type]
    if not content.startswith(expected_signature):
        raise HTTPException(
            status_code=400, detail="File contents do not match a valid PNG or JPEG image"
        )

    UPLOAD_ROOT.mkdir(parents=True, exist_ok=True)
    filename = f"{user.id}-{uuid4().hex}{safe_ext}"
    destination = (UPLOAD_ROOT / filename).resolve()
    if UPLOAD_ROOT not in destination.parents:
        raise HTTPException(status_code=400, detail="Invalid destination")

    destination.write_bytes(content)
    return {"filename": filename}


@router.post("/backup")
def create_backup(
    source: str,
    user: models.User = Depends(current_user),
):
    if not source:
        raise HTTPException(status_code=400, detail="Source is required")
    project_root = Path(".").resolve()
    source_path = (project_root / source).resolve()
    if project_root not in source_path.parents:
        raise HTTPException(status_code=400, detail="Invalid source")
    if not source_path.is_dir():
        raise HTTPException(
            status_code=400, detail="Source must be a project directory"
        )
    destination = project_root / "data" / "backups" / f"{user.id}-{uuid4().hex}"
    import shutil

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.make_archive(str(destination), "gztar", root_dir=source_path)
    return {"status": "created"}
