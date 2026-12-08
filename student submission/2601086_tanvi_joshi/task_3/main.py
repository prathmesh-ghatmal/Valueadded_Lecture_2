from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class CalculatorInput(BaseModel):
    num1:int
    num2:int
@app.post("/addition")
def addition(data:CalculatorInput):
    return{
        "result": data.num1 + data.num2
    }


