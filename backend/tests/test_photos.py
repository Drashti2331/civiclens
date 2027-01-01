from io import BytesIO

from PIL import Image

from app import images
from tests.test_complaints import COMPLAINT, client, make_headers  # noqa: F401


def jpeg_bytes():
    buffer = BytesIO()
    exif = Image.Exif()
    exif[0x010F] = "TestCamera"
    Image.new("RGB", (40, 30), "red").save(buffer, "JPEG", exif=exif)
    return buffer.getvalue()


def test_upload_and_view_photo(make_headers, monkeypatch, tmp_path):  # noqa: F811
    monkeypatch.setattr(images, "UPLOAD_DIR", tmp_path)
    owner, other = make_headers(), make_headers()
    complaint = client.post("/api/complaints", json=COMPLAINT, headers=owner).json()
    url = f"/api/complaints/{complaint['id']}/photo"
    files = {"photo": ("pothole.jpg", jpeg_bytes(), "image/jpeg")}

    assert client.post(url, files=files, headers=other).status_code == 404
    assert client.post(url, files=files, headers=owner).status_code == 201
    assert client.post(url, files=files, headers=owner).status_code == 409

    response = client.get(url, headers=owner)
    assert response.status_code == 200
    assert not Image.open(BytesIO(response.content)).getexif()
    assert client.get(url, headers=other).status_code == 404


def test_fake_image_is_rejected(make_headers, monkeypatch, tmp_path):  # noqa: F811
    monkeypatch.setattr(images, "UPLOAD_DIR", tmp_path)
    owner = make_headers()
    complaint = client.post("/api/complaints", json=COMPLAINT, headers=owner).json()
    files = {"photo": ("fake.jpg", b"this is not an image", "image/jpeg")}

    response = client.post(
        f"/api/complaints/{complaint['id']}/photo", files=files, headers=owner
    )

    assert response.status_code == 415
    assert not list(tmp_path.iterdir())