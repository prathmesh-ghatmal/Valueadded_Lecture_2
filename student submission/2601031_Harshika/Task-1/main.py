from fastapi import FastAPI

app= FastAPI()

@app.get("/health")
def heath():
    return{"Message: Everything looks good"}
