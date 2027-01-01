from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

from app.database import SessionLocal
from app.main import app
from app.models import User

client = TestClient(app)

COMPLAINT = {
    "title": "Large pothole",
    "description": "A deep pothole near the bus stop.",
    "category": "pothole",
    "latitude": 21.17,
    "longitude": 72.83,
}


@pytest.fixture
def make_headers():
    emails = []

    def make():
        email = f"test-{uuid4().hex}@example.com"
        emails.append(email)
        account = {"name": "Test User", "email": email, "password": "test-password-123"}
        client.post("/api/auth/register", json=account)
        login = client.post(
            "/api/auth/login", data={"username": email, "password": account["password"]}
        )
        return {"Authorization": f"Bearer {login.json()['access_token']}"}

    yield make

    with SessionLocal() as session:
        session.execute(delete(User).where(User.email.in_(emails)))
        session.commit()


def test_user_can_submit_and_list_complaints(make_headers):
    headers = make_headers()

    created = client.post("/api/complaints", json=COMPLAINT, headers=headers)
    assert created.status_code == 201
    assert created.json()["status"] == "submitted"
    assert created.json()["latitude"] == pytest.approx(21.17)
    assert created.json()["longitude"] == pytest.approx(72.83)

    mine = client.get("/api/complaints/mine", headers=headers)
    assert [item["id"] for item in mine.json()] == [created.json()["id"]]


def test_other_users_cannot_see_a_complaint(make_headers):
    owner, other = make_headers(), make_headers()
    complaint_id = client.post("/api/complaints", json=COMPLAINT, headers=owner).json()["id"]

    assert client.get(f"/api/complaints/{complaint_id}", headers=other).status_code == 404
    assert client.get("/api/complaints/mine", headers=other).json() == []


def test_complaints_need_login_and_valid_data(make_headers):
    assert client.post("/api/complaints", json=COMPLAINT).status_code == 401

    bad = {**COMPLAINT, "latitude": 200}
    assert client.post("/api/complaints", json=bad, headers=make_headers()).status_code == 422