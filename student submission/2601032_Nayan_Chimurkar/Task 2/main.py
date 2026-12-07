# Task 2: Basic Calculator API using FastAPI
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Task 2"}

# Addition 
@app.get("/add")
def addition(num1: int, num2: int):
    result = num1 + num2
    return {"addition": result}

# Subtraction
@app.get("/subtract")
def subtraction(num1: int, num2: int):
    result = num1 - num2
    return {"subtraction": result}

# Multiplication
@app.get("/multiply")
def multiplication(num1: int, num2: int):
    result = num1 * num2
    return {"multiplication": result}

# Division
@app.get("/divide")
def division(num1: float, num2: float):
    if num2 == 0:
        return {"error": "Cannot divide by zero"}

    result = num1 / num2
    return {"division": result}

