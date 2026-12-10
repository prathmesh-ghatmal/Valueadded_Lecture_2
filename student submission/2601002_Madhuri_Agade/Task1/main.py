from fastapi import FastAPI
# from pydantic import BaseModel
app = FastAPI()

@app.get("/health")
def health():
    return {
        "message":"Everything is fine"
    }
@app.post("/add")
def addition(num1,num2):
    return{
        "result" : num1+num2
    }