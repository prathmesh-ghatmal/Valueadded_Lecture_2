from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CalculatorInput(BaseModel):
    num1: float
    num2: float

@app.post("/add")
def add(data: CalculatorInput):
    return {"result": data.num1 + data.num2}

@app.post("/subtract")
def subtract(data: CalculatorInput):
    return {"result": data.num1 - data.num2}

@app.post("/multiply")
def multiply(data: CalculatorInput):
    return {"result": data.num1 * data.num2}

@app.post("/divide")
def divide(data: CalculatorInput):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": data.num1 / data.num2}
