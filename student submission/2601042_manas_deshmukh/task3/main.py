
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class CalculatorInput(BaseModel):
    num1: float
    num2: float


@app.post("/addition")
def add(data: CalculatorInput):
    result = data.num1 + data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@app.post("/subtraction")
def subtract(data: CalculatorInput):
    result = data.num1 - data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@app.post("/multiplication")
def multiply(data: CalculatorInput):
    result = data.num1 * data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }


@app.post("/division")
def divide(data: CalculatorInput):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    result = data.num1 / data.num2
    return {
        "num1": data.num1,
        "num2": data.num2,
        "result": result
    }
