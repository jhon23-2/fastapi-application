from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"message":"Hello from fastApi!"}

# fastapi -> id passthrough url 

@app.get('/{id}')
def index_id(id: int):
    return {"message": f"Hello from {id}"}