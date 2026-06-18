from fastapi import HTTPException, FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

@app.get("/first")
def first():
    return {"message": "hello this the first api"}

@app.get("/about")
def about():
    return {"name": "neeraj", "project": "stock predictor", "version": 1}

@app.get("/add/{a}/{b}")
def addition(a: int, c: int):
    return {"sum": a+c}

@app.get("/greet")
def greet(name:str = "stranger"):
    outp = f"hello {name}"
    return{"greeting": outp}

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

