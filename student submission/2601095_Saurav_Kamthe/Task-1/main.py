from fastapi import FastAPI


# creating HTTP Server
app=FastAPI(title="health_check api")

@app.get("/health")
def home():
    return {
        "message":"every thing is fine"
    }

