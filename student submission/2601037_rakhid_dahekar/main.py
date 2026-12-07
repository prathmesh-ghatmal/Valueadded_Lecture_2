from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        
        "message": "Welcome to my first API"
    }
@app.get("/health")
def health_check():
    return{
        "message":"i am fine"
    }