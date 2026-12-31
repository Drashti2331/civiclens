from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import delete

from app.database import SessionLocal
from app.main import app
from app.models import User

client = TestClient(app)


def test_login_and_read_profile():
    email = f"test-{uuid4().hex}@example.com"
    password = "test-password-123"

    try:
        client.post(
            "/api/auth/register",
            json={"name": "Test User", "email": email, "password": password},
        )

        wrong = client.post("/api/auth/login", data={"username": email, "password": "wrong-password"})
        assert wrong.status_code == 401

        login = client.post("/api/auth/login", data={"username": email, "password": password})
        assert login.status_code == 200
        token = login.json()["access_token"]

        me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
        assert me.status_code == 200
        assert me.json()["email"] == email
    finally:
        with SessionLocal() as session:
            session.execute(delete(User).where(User.email == email))
            session.commit()


def test_profile_needs_a_valid_token():
    assert client.get("/api/auth/me").status_code == 401

    response = client.get("/api/auth/me", headers={"Authorization": "Bearer not-a-token"})
    assert response.status_code == 401