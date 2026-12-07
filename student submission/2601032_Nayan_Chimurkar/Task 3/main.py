# Task 3: Basic Arithmetic Operations API using FastAPI with Pydantic Models
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/add")
def addition(data: Numbers):
    return {"addition": data.num1 + data.num2}

@app.post("/subtract")
def subtraction(data: Numbers):
    return {"subtraction": data.num1 - data.num2}

@app.post("/multiply")
def multiplication(data: Numbers):
    return {"multiplication": data.num1 * data.num2}

@app.post("/divide")
def division(data: Numbers):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    return {"division": data.num1 / data.num2}

