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
ALLOWED_TYPES = {"image/png", "image/jpeg"}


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
    if not file:
        raise HTTPException(status_code=400, detail="Use an image file")

    if file.filename and file.filename.split(".")[-1].lower() not in {"png", "jpeg"}:
        raise HTTPException(
            status_code=400, detail="Only supports png or jpeg image format"
        )

    UPLOAD_ROOT.mkdir(parents=True, exist_ok=True)
    filename = f"{user.id}-{uuid4().hex}.jpg"
    destination = (UPLOAD_ROOT / filename).resolve()
    if UPLOAD_ROOT not in destination.parents:
        raise HTTPException(status_code=400, detail="Invalid destination")
    content = file.file.read()

    # check file size here to mitigate chunk upload problem.
    if len(content) >= 1_000_000:
        raise HTTPException(
            status_code=400, detail="Image size must be lesser than 1MB"
        )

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
