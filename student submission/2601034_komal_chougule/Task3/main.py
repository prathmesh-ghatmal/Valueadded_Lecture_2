from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class CalculatorInput(BaseModel):
    num1 : int
    num2 : int
    
@app.post("/add")
def addition(data:CalculatorInput):
    return {"result": data.num1 + data.num2}

@app.post("/sub")
def substraction(data:CalculatorInput):
    return {"result": data.num1 - data.num2}

@app.post("/mul")
def multiplication(data:CalculatorInput):
    return {"result": data.num1 * data.num2}

@app.post("/div")
def division(data:CalculatorInput):
    if data.num2 == 0:
        return "Division Zero error"
    else:
      return {"result": data.num1 / data.num2}