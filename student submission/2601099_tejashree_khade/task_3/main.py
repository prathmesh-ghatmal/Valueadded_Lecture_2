from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class CalculatorInput(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def add(data:CalculatorInput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/sub")
def sub(data:CalculatorInput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/mul")
def mul(data:CalculatorInput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/div")
def div(data:CalculatorInput):
    try: 
        return{
            "result":data.num1//data.num2
        }
    except ZeroDivisionError:
        print("Cannot Divide by zero")
