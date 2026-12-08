from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"])


@app.get("/health")

def health():
    return{
        "result" : "Server is working fine"
    }

class CalculatorInput(BaseModel):
    num1:int
    num2:int 

@app.post("/add")

def addition(data: CalculatorInput):
    return{
        "result": data.num1 + data.num2
    }

@app.post("/sub")

def subtraction(data: CalculatorInput):
    return{
        "result": data.num1 - data.num2
    }

@app.post("/mul")

def multiplication(data: CalculatorInput):
    return{
        "result": data.num1 * data.num2
    }

@app.post("/div")

def division(data: CalculatorInput):
    try:
        result = data.num1 / data.num2
    except:
        return "Division by zero"
    return{
        "result": data.num1 / data.num2
    }

