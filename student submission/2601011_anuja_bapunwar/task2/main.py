from fastapi import FastAPI

app = FastAPI()


@app.post("/add")
def addition(num1: int, num2: int):
    return {
        "result": num1 + num2
    }

# Subtraction
@app.post("/sub")
def subtraction(num1: int, num2: int):
    return {
        "result": num1 - num2
    }

# Multiplication
@app.post("/mult")
def multiplication(num1: int, num2: int):
    return {
        "result": num1 * num2
    }

# Division
@app.post("/div")
def division(num1: float, num2: float):
    if num1 == 0 and num2 == 0:
        return {
            "error": "Cannot divide by zero"
        }

    return {
        "result": num1 / num2
    }
