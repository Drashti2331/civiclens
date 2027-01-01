from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from fastapi.responses import FileResponse
from geoalchemy2 import WKTElement
from sqlalchemy import select

from app import images
from app.database import SessionLocal
from app.dependencies import get_current_user
from app.models import Complaint, ComplaintPhoto, User
from app.schemas import ComplaintCreate, ComplaintOut
router = APIRouter(prefix="/api/complaints", tags=["complaints"])


@router.post("", response_model=ComplaintOut, status_code=status.HTTP_201_CREATED)
def create_complaint(data: ComplaintCreate, user: User = Depends(get_current_user)):
    complaint = Complaint(
        user_id=user.id,
        title=data.title,
        description=data.description,
        category=data.category,
        # PostGIS expects longitude first, then latitude
        location=WKTElement(f"POINT({data.longitude} {data.latitude})", srid=4326),
    )
    with SessionLocal() as session:
        session.add(complaint)
        session.commit()
        session.refresh(complaint)
        return complaint


@router.get("/mine", response_model=list[ComplaintOut])
def my_complaints(user: User = Depends(get_current_user)):
    with SessionLocal() as session:
        query = (
            select(Complaint)
            .where(Complaint.user_id == user.id)
            .order_by(Complaint.created_at.desc(), Complaint.id.desc())
        )
        return session.scalars(query).all()


@router.get("/{complaint_id}", response_model=ComplaintOut)
def read_complaint(complaint_id: int, user: User = Depends(get_current_user)):
    with SessionLocal() as session:
        complaint = session.get(Complaint, complaint_id)

        if complaint is None or (complaint.user_id != user.id and user.role != "admin"):
            raise HTTPException(status_code=404, detail="Complaint not found")
        return complaint

def find_complaint(session, complaint_id: int, user: User) -> Complaint:
    complaint = session.get(Complaint, complaint_id)
    if complaint is None or (complaint.user_id != user.id and user.role != "admin"):
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint


def find_photo(session, complaint_id: int) -> ComplaintPhoto | None:
    query = select(ComplaintPhoto).where(ComplaintPhoto.complaint_id == complaint_id)
    return session.scalars(query).first()


@router.post("/{complaint_id}/photo", status_code=status.HTTP_201_CREATED)
def upload_photo(
    complaint_id: int, photo: UploadFile, user: User = Depends(get_current_user)
):
    with SessionLocal() as session:
        find_complaint(session, complaint_id, user)
        if find_photo(session, complaint_id):
            raise HTTPException(status_code=409, detail="This complaint already has a photo")

        filename = images.save_photo(photo.file.read(images.MAX_BYTES + 1))
        session.add(ComplaintPhoto(complaint_id=complaint_id, filename=filename))
        session.commit()
    return {"detail": "Photo uploaded"}


@router.get("/{complaint_id}/photo")
def read_photo(complaint_id: int, user: User = Depends(get_current_user)):
    with SessionLocal() as session:
        find_complaint(session, complaint_id, user)
        photo = find_photo(session, complaint_id)

    if photo is None or not (images.UPLOAD_DIR / photo.filename).is_file():
        raise HTTPException(status_code=404, detail="Photo not found")
    return FileResponse(images.UPLOAD_DIR / photo.filename, media_type="image/jpeg")