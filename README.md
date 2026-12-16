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