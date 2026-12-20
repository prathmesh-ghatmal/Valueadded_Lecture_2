from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }

@app.get("/about")
def about():
    return {
        "name": "Shekhar Sonawane",
        "course": "MCA",
        "college": "IMCC Pune"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }