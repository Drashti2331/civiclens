from datetime import datetime

from geoalchemy2 import Geography, Geometry
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, String, Text, cast, func
from sqlalchemy.orm import Mapped, column_property, mapped_column

from app.database import Base

class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("role IN ('citizen', 'admin')", name="ck_users_role"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), server_default="citizen")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

class Complaint(Base):
    __tablename__ = "complaints"
    __table_args__ = (
        CheckConstraint(
            "category IN ('pothole', 'garbage', 'water_leakage', "
            "'streetlight', 'drainage', 'infrastructure')",
            name="ck_complaints_category",
        ),
        CheckConstraint(
            "status IN ('submitted', 'in_progress', 'resolved', 'rejected')",
            name="ck_complaints_status",
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(30))
    status: Mapped[str] = mapped_column(String(20), server_default="submitted")
    location = mapped_column(Geography("POINT", srid=4326), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    latitude = column_property(func.ST_Y(cast(location.column, Geometry)))
    longitude = column_property(func.ST_X(cast(location.column, Geometry)))

class ComplaintPhoto(Base):
    __tablename__ = "complaint_photos"

    id: Mapped[int] = mapped_column(primary_key=True)
    complaint_id: Mapped[int] = mapped_column(
        ForeignKey("complaints.id", ondelete="CASCADE"), unique=True
    )
    filename: Mapped[str] = mapped_column(String(50))