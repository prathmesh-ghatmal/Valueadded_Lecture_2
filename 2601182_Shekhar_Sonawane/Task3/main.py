from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class CalculatorInput(BaseModel):
    num1: float
    num2: float


@app.post("/add")
def addition(data: CalculatorInput):
    return {"result": data.num1 + data.num2}


@app.post("/subtract")
def subtraction(data: CalculatorInput):
    return {"result": data.num1 - data.num2}


@app.post("/multiply")
def multiplication(data: CalculatorInput):
    return {"result": data.num1 * data.num2}


@app.post("/divide")
def division(data: CalculatorInput):
    if data.num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    return {"result": data.num1 / data.num2}