from fastapi import HTTPException, Depends
from db.db_models import PersonDB
from db.database import get_db
from sqlalchemy.orm import Session

def get_person_by_identifier(person_id: int, db: Session = Depends(get_db)) -> PersonDB:
    personDb = db.query(PersonDB).filter(PersonDB.id == person_id).first()

    if personDb is None:
        raise HTTPException(status_code=204, detail=f"person with id {person_id} not found!") 

    return personDb