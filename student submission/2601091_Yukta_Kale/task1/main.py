from fastapi import FastAPI

# creating HTTP Server
app=FastAPI()

@app.get("/health")
def health():
    return {
        "message":"eveything is fine"
    }
