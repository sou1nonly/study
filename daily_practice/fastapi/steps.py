from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn 

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"id": user_id}

@app.get("/search")
def search(q: str, limit: int = 10):
    return {"query": q, "limit": limit}

class CreateUser(BaseModel):
    name: str
    age: int
    email: str = "none"

@app.post("/users", status_code=201)
def create_user(user: CreateUser):
    return {"created": user.name, "age": user.age}

#raise HTTPException(status_code=404, detail="Not Found")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)