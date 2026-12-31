from app.database import SessionLocal
from app.models import User


def test_new_user_is_a_citizen_by_default():
    with SessionLocal() as session:
        user = User(name="Test", email="test@example.com", hashed_password="not-real")
        session.add(user)
        session.flush()
        session.refresh(user)

        assert user.id is not None
        assert user.role == "citizen"

        session.rollback()