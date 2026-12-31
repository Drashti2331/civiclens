import sys

from sqlalchemy import select

from app.database import SessionLocal
from app.models import User

if len(sys.argv) != 2:
    sys.exit("Usage: python -m app.make_admin email@example.com")

with SessionLocal() as session:
    email = sys.argv[1].strip().lower()
    user = session.scalars(select(User).where(User.email == email)).first()
    if user is None:
        sys.exit("No user with that email")
    user.role = "admin"
    session.commit()
    print(f"{email} is now an admin")