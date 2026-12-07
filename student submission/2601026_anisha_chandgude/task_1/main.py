from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def home():
    return {
        "message": "Everything is fine"
    }