from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from db.database import get_db
from db.db_models import PersonDB
from models import PersonCreate, PersonResponse
from helpers import get_person_by_identifier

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


# GET endpoint - Get all persons
@app.get("/persons", response_model=List[PersonResponse])
def get_all_persons(db: Session = Depends(get_db)):
    # Query all persons from database
    persons = db.query(PersonDB).all()
    return persons


# GET endpoint - Get person by ID
@app.get("/person/{person_id}", response_model=PersonResponse)
def get_person_by_id(person_id: int, db: Session = Depends(get_db)):
    # Query person by ID
    person = get_person_by_identifier(person_id, db)
    return person


# DELETE endpoint - Delete person by ID
@app.delete("/person/{person_id}")
def delete_person(person_id: int, db: Session = Depends(get_db)):
    # Query person by ID
    person = get_person_by_identifier(person_id, db)
    # Delete the person from database
    db.delete(person)

    # Commit the transaction
    db.commit()

    # Return success message
    return {"message": f"Person with id {person_id} deleted successfully"}


@app.put('/person/{person_id}', response_model=PersonResponse)
def update_person(person_id: int, person_update:PersonCreate, db: Session = Depends(get_db)):
    person = get_person_by_identifier(person_id, db)
    
    person.name = person_update.name
    person.age = person_update.age
    person.last_name = person_update.last_name

    # Commit changes to the database
    db.commit()

    # Refresh to get updated data
    db.refresh(person)

    # Return the updated person
    return person

    # Return updated person 
    return person
    
    

