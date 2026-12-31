from fastapi import APIRouter, Depends
from sqlalchemy import select

from app.database import SessionLocal
from app.dependencies import require_admin
from app.models import User
from app.schemas import UserOut

router = APIRouter(
    prefix="/api/admin", tags=["admin"], dependencies=[Depends(require_admin)]
)


@router.get("/users", response_model=list[UserOut])
def list_users():
    with SessionLocal() as session:
        return session.scalars(select(User).order_by(User.id)).all()