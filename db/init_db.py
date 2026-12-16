from db.database import engine, Base
from db.db_models import PersonDB

# Create all tables
Base.metadata.create_all(bind=engine)
print("Database tables created successfully!")
