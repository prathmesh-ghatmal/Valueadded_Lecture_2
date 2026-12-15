from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(CORSMiddleware,
        allow_origins=["*"],
        allow_headers=["*"],
        allow_methods=["*"]
        )


class para(BaseModel):
    num1:int
    num2:int

@app.get("/health")
def health():
    return {
        "message" :"Everything is not fine"
    }

@app.post("/add")
def add(data:para):
    return{
        "result":data.num1 + data.num2
    }


@app.post("/mul")
def mul(data:para):
    return{
        "result":data.num1 * data.num2
    }
@app.post("/sub")
def sub(data:para):
    return{
        "result":data.num2 - data.num1
    }
@app.post("/div")
def div(data:para):
    if data.num2 == 0:
        return { "result" :"Cannot be divide by Zero"}
    return{
        "result" : data.num1 // data.num2
        }

