from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class CalculatorInput(BaseModel):
    num1: float
    num2: float


@app.post("/add")
def addition(data: CalculatorInput):
    return {"result": data.num1 + data.num2}


@app.post("/sub")
def subtraction(data: CalculatorInput):
    return {"result": data.num1 - data.num2}


@app.post("/mul")
def multiplication(data: CalculatorInput):
    return {"result": data.num1 * data.num2}


@app.post("/div")
def division(data: CalculatorInput):
    if data.num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"result": data.num1 / data.num2}


@app.post("/mod")
def modulus(data: CalculatorInput):
    if data.num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot calculate modulo by zero")
    return {"result": data.num1 % data.num2}


@app.post("/fdiv")
def floor_division(data: CalculatorInput):
    if data.num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"result": data.num1 // data.num2}


@app.post("/pow")
def power(data: CalculatorInput):
    return {"result": data.num1 ** data.num2}


@app.post("/equal")
def equal(data: CalculatorInput):
    return {"result": data.num1 == data.num2}