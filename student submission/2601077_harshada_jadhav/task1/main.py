# from fastapi import FastAPI

# app = FastAPI()

# @app.get("/")
# def home():
#     return {
#         "message": "Welcome to my first API"
#     }
from fastapi import FastAPI
app=FastAPI()
@app.post("/add")
def addition(num1:int,num2:int):
    return {
        "result":num1+num2
    }
    
# @app.get("/sub")
# def substraction(num1:int,num2:int):
#     return {
#         "result":num1-num2
#     }
    
