from pydantic import BaseModel

# this is pydantic Model
# 1. This pydantic Model offerts us to validate the request/responses
# 2. No database iteraction
# 3. Client-api iteraction

class PersonCreate(BaseModel):
    """Used for creating a new person (no ID needed)"""
    name: str
    age: int
    last_name: str

class PersonResponse(BaseModel):
    """Used for returning person data (includes ID from database)"""
    id: int
    name: str
    age: int
    last_name: str

    class Config:
        from_attributes = True  # Allows converting SQLAlchemy model to Pydantic
    