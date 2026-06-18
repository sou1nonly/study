import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI()

students_db = {
    "rahul": {"name": "Rahul", "subjects": {"math": 85, "science": 70}},
    "priya": {"name": "Priya", "subjects": {"math": 80, "science": 92}},
    "amit": {"name": "Amit", "subjects": {"math": 78, "science": 95}},
    "neha": {"name": "Neha", "subjects": {"math": 91, "science": 88}},
}

@app.get("/students")
def students():
    return {"students": list(students_db.keys())}

@app.get("/students/{name}")
def students(name:str):
    if(name not in list(students_db.keys())):
        raise HTTPException(status_code=404, detail="student not found")
    else:
        return {"student": name, "details": students_db[name]}
    
@app.get("/students/{name}/average")
def average_score(name:str):
    if(name not in list(students_db.keys())):
        raise HTTPException(status_code=404, detail="student not found")
    else:
        average = 0
        marks = []
        student = students_db[name]
        sub = student["subjects"]

        for i in list(sub.keys()):
            marks.append(sub[i])

        average = sum(marks)/len(marks)

        return {"student": name, "average": average}

@app.get("/top")
def top(subject: str):
    scores = {}
    for student, data in students_db.items():
        if subject in data["subjects"]:
            scores[student] = data["subjects"][subject]
        else:
            raise HTTPException(status_code=404, detail="subject not found")
        
    top_score = max(scores, key = scores.get)
    return {"subject": subject, "top student": top_score, "marks": scores[top_score]}

class new_student(BaseModel):
    name: str
    math_score: int
    science_score: int

@app.post("/students", status_code=201)
def create_student(add: new_student):
    if add.name in list(students_db.keys()):
        raise HTTPException(status_code=400, detail="student already exists")
    else:
        students_db[add.name] = {"name": add.name, "subjects": { "math": add.math_score, "science": add.science_score}}
        return {"status": "new student added", "details": students_db[add.name]}

@app.delete("/students/{name}")
def delete_student(name: str):
    if name in list(students_db.keys()):
        students_db.pop(name)
        return {"status": "user deleted"}
    else:
        raise HTTPException(status_code=404, detail="student does not exist")


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8080)

