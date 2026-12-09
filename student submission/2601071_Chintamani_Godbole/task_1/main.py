
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {
        "message": "Server is running"
    }

@app.post("/addition")
def addition(num1:int,num2:int):
    return{"result":num1 + num2}
    
