from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()#create Fastapi application
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"])




class CalculatorInput(BaseModel):
    num1 : int
    num2 : int

@app.get("/")
def home():
    return{
        "message" : "calculator api is working"
    }

@app.post("/add")
def addition(data:CalculatorInput):
    return{
        "result" : data.num1 + data.num2
    }

@app.post("/subtract")
def subtraction(data:CalculatorInput):
    return {
        "result": data.num1 - data.num2
    }

@app.post("/multiplication")
def multiplication(data:CalculatorInput):
    return {
        "result": data.num1 * data.num2
    }
@app.post("/divide")
def devide(data: CalculatorInput):
    if data.num2 == 0:
        return{"error": "cannot devide by zero"}
    return{"result": data.num1 /data.num2}
