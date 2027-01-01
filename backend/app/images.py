from io import BytesIO
from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException
from PIL import Image, ImageOps

UPLOAD_DIR = Path(__file__).resolve().parent.parent / "uploads"
MAX_BYTES = 5 * 1024 * 1024
MAX_PIXELS = 25_000_000
ALLOWED_FORMATS = {"JPEG", "PNG", "WEBP"}


def save_photo(data: bytes) -> str:
    """Check the image, strip its metadata and save it. Returns the file name."""
    if len(data) > MAX_BYTES:
        raise HTTPException(status_code=413, detail="Photo must be 5 MB or smaller")

    invalid = HTTPException(status_code=415, detail="Upload a JPEG, PNG or WEBP photo")
    try:
        image = Image.open(BytesIO(data))
        if image.format not in ALLOWED_FORMATS or image.width * image.height > MAX_PIXELS:
            raise invalid
        image = ImageOps.exif_transpose(image).convert("RGB")
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError):
        raise invalid

    image.thumbnail((1600, 1600))
    UPLOAD_DIR.mkdir(exist_ok=True)
    filename = f"{uuid4().hex}.jpg"
    # Saving a new JPEG drops the original metadata, including GPS position
    image.save(UPLOAD_DIR / filename, "JPEG", quality=85)
    return filename