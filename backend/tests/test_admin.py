from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import delete, update

from app.database import SessionLocal
from app.main import app
from app.models import User

client = TestClient(app)


def test_only_admins_can_list_users():
    email = f"test-{uuid4().hex}@example.com"
    password = "test-password-123"

    try:
        client.post("/api/auth/register", json={"name": "Test User", "email": email, "password": password})
        login = client.post("/api/auth/login", data={"username": email, "password": password})
        headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

        assert client.get("/api/admin/users", headers=headers).status_code == 403

        with SessionLocal() as session:
            session.execute(update(User).where(User.email == email).values(role="admin"))
            session.commit()

        assert client.get("/api/admin/users", headers=headers).status_code == 200
    finally:
        with SessionLocal() as session:
            session.execute(delete(User).where(User.email == email))
            session.commit()