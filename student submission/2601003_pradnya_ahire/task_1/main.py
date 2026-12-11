from fastapi import FastAPI

app = FastAPI()

@app.get("/HealthCheck")
def health():
    return {
        "message": "Health is Good"
    }