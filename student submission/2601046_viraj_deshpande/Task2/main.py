from fastapi import FastAPI
app = FastAPI()
@app.post("/addition")
def add(num1:int,num2:int):
    result = num1 + num2

    return{"number1":num1,
           "number2":num2,
           "total":result}

@app.post("/subtraction")
def subtract(num1:int,num2:int):
    result = num1 - num2

    return{"number1":num1,
           "number2":num2,
           "total":result}

@app.post("/division")
def div(num1:int,num2:int):
    result = num1//num2

    return {"number1":num1,
            "number2":num2,
            "result":result}

@app.post("/multiplication")
def mul(num1:int,num2:int):
    result = num1*num2

    return {"number1":num1,
            "number2":num2,
            "result":result}