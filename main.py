from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from db_models import PersonDB
from models import PersonCreate, PersonResponse

app = FastAPI()


# POST endpoint - Create a person and save to database
@app.post("/person", response_model=PersonResponse)
def create_person(person: PersonCreate, db: Session = Depends(get_db)):
    # Create SQLAlchemy model instance from Pydantic model
    db_person = PersonDB(
        name=person.name,
        age=person.age,
        last_name=person.last_name
    )

    # Add to database session
    db.add(db_person)

    # Commit the transaction (save to database)
    db.commit()

    # Refresh to get the generated ID
    db.refresh(db_person)

    # Return the saved person (with ID from database)
    return db_person
