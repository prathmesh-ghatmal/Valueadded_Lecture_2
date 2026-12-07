from fastapi import FastAPI

app = FastAPI()

@app.post("addition")
def addition(num1:int, num2:int):
    return{
        "result": num1 + num2
    }

@app.post("/substraction")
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
def division(num1:int, num2:int):
    return{
        "result": num1 /num2
    }
