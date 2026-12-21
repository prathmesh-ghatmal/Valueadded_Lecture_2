from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class calculatorInput(BaseModel):
    num1:int
    num2:int
@app.post("/add")
def add(data:calculatorInput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/multi")
def multi(data:calculatorInput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/sub")
def sub(data:calculatorInput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/div")
def div(data:calculatorInput):
    return{
        "result":data.num1/data.num2
    }