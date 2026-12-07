
from fastapi import FastAPI

app = FastAPI()


# Endpoint 1: Home
@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }


# # Endpoint 2: About
# @app.get("/about")
# def about():
#     return {
#         "name": "Shivam",
#         "course": "MCA",
#         "college": "MES IMCC Pune"
#     }


# # Endpoint 3: Health
# @app.get("/health")
# def health():
#     return {
#         "status": "healthy",
#         "message": "Application is running"
#     }


@app.post("/get")
def addition (num:int,num2:int):
    return {
        "result" : num + num2 
    }





@app.post("/multi")
def multiple (num:int,num2:int):
    return {
        "result" : num * num2 
    }
