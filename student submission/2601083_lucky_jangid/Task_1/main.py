from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {
        "message" :"Everything is fine"
    }

@app.post("/add")
def add(num1:int,num2:int):
    return{
        "result":num1 + num2
    }

