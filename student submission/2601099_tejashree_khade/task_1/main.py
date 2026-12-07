from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Addition(BaseModel):
    num1:int
    num2:int

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }

@app.get("/health")
def health():
    return {
        "message": "Everything is Fine"
    }
@app.get("/add")
def add(data:Addition):
    return{
        "result":data.num1+data.num2
    }
@app.post("/sub")
def sub(num1:int,num2:int):
    return{
        "result":num1-num2
    }