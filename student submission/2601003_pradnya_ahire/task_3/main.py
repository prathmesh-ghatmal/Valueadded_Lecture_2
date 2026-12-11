
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/health")
def health():
    return {
        "message": "Everything is Fine"
    }

class CalculatorInput(BaseModel):
    num1: int
    num2: int

@app.post("/add")
def addition(data: CalculatorInput):
    return {
        "result": data.num1 + data.num2
    }

@app.post("/subtract")
def subtraction(data: CalculatorInput):
    return {
        "result": data.num1 - data.num2
    }

@app.post("/multiply")
def multiplication(data: CalculatorInput):
    return {
        "result": data.num1 * data.num2
    }

@app.post("/division")
def addition(data: CalculatorInput):
    if data.num2 == 0:

        return {
            "message": "Divison by zero"
    }
    else:
        return{
            "result": data.num1 / data.num2

        }
