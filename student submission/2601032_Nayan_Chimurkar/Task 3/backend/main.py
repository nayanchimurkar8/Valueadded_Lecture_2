from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class Numbers(BaseModel):
    num1: float
    num2: float
    operation: str

@app.post("/calculate")
def calculate(data: Numbers):

    if data.operation == "add":
        result = data.num1 + data.num2

    elif data.operation == "subtract":
        result = data.num1 - data.num2

    elif data.operation == "multiply":
        result = data.num1 * data.num2

    elif data.operation == "divide":
        if data.num2 == 0:
            return {"result": "Cannot divide by zero"}
        result = data.num1 / data.num2

    else:
        return {"result": "Invalid operation"}

    return {"result": result}