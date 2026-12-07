from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

@app.get("/health")
def health_check():
    return {
        "message": "Welcome to my first API"
    }
class CaluculatorInput(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def addition(data:CaluculatorInput):
    return{
        "result":data.num1+data.num2
    }