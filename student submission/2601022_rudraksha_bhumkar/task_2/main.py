from fastapi import FastAPI

app = FastAPI()

@app.post("/add")

def addition(num1:int, num2:int):
    return{
        "result": num1 + num2
    }

@app.post("/sub")

def subtraction(num1:int, num2:int):
    return{
        "result": num1 - num2
    }

@app.post("/mul")

def multiplication(num1:int, num2:int):
    return{
        "result": num1 * num2
    }

@app.post("/div")

def division(num1:int, num2:int):
    try:
        result = num1 / num2 
    except:
        return "Division by zero"
    return{
        "result": num1 / num2
    }