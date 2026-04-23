from database import engine
from models import DBModelBase

# Create tables
DBModelBase.metadata.create_all(engine)

print("Database initialized successfully!")