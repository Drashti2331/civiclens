from app.database import Base, engine
from app.models import User  # noqa: F401  (registers the users table)

Base.metadata.create_all(engine)
print("Tables created")