from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(CORSMiddleware, allow_origins=["*"])
allow_headers=["*"]
allow_methods=["*"]

@app.post("addition")
def addition(num1:int, num2:int):
    return{
        "result": num1 + num2
    }

@app.post("/subtraction")
def substraction (num:int, num2:int):
    return{
        "result": 'num1-num2'
    }

@app.post("/multiplication")
def multiplication(num1:int, num2:int):
    return{
        "result": num1*num2
    }

@app.post("/division")
def division(num1:int, num2:int): # need to add exception handling here
    return{
        "result": num1 /num2
    }
