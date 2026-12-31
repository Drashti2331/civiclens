from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import delete, select

from app.database import SessionLocal
from app.main import app
from app.models import User
from app.security import verify_password

client = TestClient(app)


def test_register_user():
    email = f"test-{uuid4().hex}@example.com"
    payload = {"name": "Test User", "email": email, "password": "test-password-123"}

    try:
        response = client.post("/api/auth/register", json=payload)
        assert response.status_code == 201
        assert response.json()["role"] == "citizen"
        assert "password" not in response.json()
        assert "hashed_password" not in response.json()

        with SessionLocal() as session:
            user = session.scalars(select(User).where(User.email == email)).one()
            assert user.hashed_password != payload["password"]
            assert verify_password(payload["password"], user.hashed_password)

        duplicate = client.post("/api/auth/register", json=payload)
        assert duplicate.status_code == 409
    finally:
        with SessionLocal() as session:
            session.execute(delete(User).where(User.email == email))
            session.commit()


def test_short_password_is_rejected():
    payload = {"name": "Test User", "email": "short@example.com", "password": "123"}

    response = client.post("/api/auth/register", json=payload)

    assert response.status_code == 422