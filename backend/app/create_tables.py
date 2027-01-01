from app.database import Base, engine
from app.models import Complaint, ComplaintPhoto, User  # noqa: F401

Base.metadata.create_all(engine)
print("Tables created")