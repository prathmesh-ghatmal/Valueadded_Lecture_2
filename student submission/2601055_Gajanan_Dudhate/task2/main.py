

from fastapi import FastAPI

app = FastAPI()

@app.post("/add")
def add(num1: int, num2: int):
    return {"result": num1 + num2}


@app.post("/sub")
def sub(num1: int, num2: int):
    return {"result2": num1 - num2}


@app.post("/multi")
def multi(num1: int, num2: int):
    return {"result3": num1 * num2}


@app.post("/div")
def div(num1: int, num2: int):
    return {"result4": num1 / num2}
