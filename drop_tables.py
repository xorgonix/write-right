from sqlalchemy import create_engine
from app.database import Base
from app.models import User, WritingSample

# Create an engine to connect to the database
engine = create_engine("sqlite:///./test.db")

# Drop all tables
Base.metadata.drop_all(bind=engine)

print("Tables dropped successfully.")
