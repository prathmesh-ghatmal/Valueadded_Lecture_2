from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(CORSMiddleware,allow_origins = ["*"],allow_headers = ["*"],allow_methods = ["*"])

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
    
@app.post("/mod")
def modulus(data:CalculatorInput):
    return {"result": data.num1 % data.num2}

@app.post("/fdiv")
def Floordivision(data:CalculatorInput):
    return {"result": data.num1 // data.num2}

@app.post("/pow")
def Power(data:CalculatorInput):
    return {"result": data.num1 ** data.num2}

@app.post("/equal")
def Equal(data:CalculatorInput):
    return {"result": data.num1 == data.num2}