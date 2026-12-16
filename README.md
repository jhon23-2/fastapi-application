### Install all dependencies
pip install -r requirements.txt


### run the application using uvicorn 
uvicorn main:app --reload


### main 
main is the name of the python file 

### app
app is the name of the fastapi application 

### database.py file connection (DATABASE_URL)

1. DATABASE_URL = "mysql+pymysql://root:rootpassword2@localhost:3306/persondb"

mysql -> this is why we are using mysql 
+pymysql -> python mysql driver 
//root -> database username
:rootpassword2 -> database password
@localhost -> host 
3306 -> port 
/persondb -> database name

like this looks like the format  dialect+driver://username:password@host:port/database


### useful database methods (db)

1. query -> this methods is used to do queries to the database from any personDB Model
2. query(AnyModelDB).all() -> this retrieve all data inside the database
3. query(AnyModelDB).filter() -> used to filter by any attribute of the model 
4. db.add() -> used to add to the stage aread an any modeldb
5. db.commit() -> used to commit the staged modelsdb 
6. db.delete(modeldb) -> used to delete any modeldb
7. db.refresh(modeldb) -> refrest to get the latest information of the modeldb 


### DTO patterns in python using BasedModel

take a look at this script 

---  


    class PersonResponse(BaseModel):
    """Used for returning person data (includes ID from database)"""
    id: int
    name: str
    age: int
    last_name: str
    
    class Config:
        from_attributes = True  # Allows converting SQLAlchemy model to Pydantic

--- 

1. class Config 

this nested class needs to be called as Config so the BasedModel 
reconizes the class as a nested class configuration for PersonResponse

2.  from_attributes = True

as you saw in the comment above this attribute HAS TO BE the same as from_attributes
to the class BaseModel reconizes as custom attribute 

this attribute is going to allows you conver automatically form SQLAlchemy model to Pydantic
