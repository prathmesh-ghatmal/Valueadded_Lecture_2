
from fastapi import FastAPI

app = FastAPI()


@app.post("/get")
def division (num:int,num2:int):

    try :
        return {
            "result" : num//num2 
        }

    except:
        return {
            "result" : "Zero Division Error"

        }