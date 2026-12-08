from fastapi import FastAPI
app = FastAPI()

@app.get("/health")
def health():
    return{
        "message" : "Welcome to my first API"
    }


