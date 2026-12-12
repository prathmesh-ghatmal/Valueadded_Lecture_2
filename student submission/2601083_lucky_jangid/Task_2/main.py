from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {
        "message" :"Everything is not fine"
    }

@app.post("/mul")
def mul(num1:int,num2:int):
    return{
        "result":num1 * num2
    }

@app.post("/sub")
def subb(num1:int,num2:int):
    return{
        "result":num2 - num1
    }

@app.post("/div")
def div(num1:int,num2:int):
    return {
        "return":num1//num2
    }