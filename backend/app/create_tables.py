from app.database import Base, engine
from app.models import Complaint, User  # noqa: F401  (registers the tables)

Base.metadata.create_all(engine)
print("Tables created")