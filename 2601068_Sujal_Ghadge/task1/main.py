from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }

@app.post("/add")
def addititon(num1:int,num2:int):
    return{
        "result":num1+num2
    }

@app.post("/multi")
def multiplication(num1:int,num2:int):
    return{
        "result":num1*num2
    }