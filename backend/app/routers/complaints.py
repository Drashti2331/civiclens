from fastapi import APIRouter, Depends, HTTPException, status
from geoalchemy2 import WKTElement
from sqlalchemy import select

from app.database import SessionLocal
from app.dependencies import get_current_user
from app.models import Complaint, User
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