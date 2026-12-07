from fastapi import FastAPI
app = FastAPI()



@app.post("/add")
def addition(num1:int,num2:int):
    return{
        "result" : num1 + num2
    }

@app.post("/subtract")
def subtraction(num1: int, num2: int):
    return {
        "result": num1 - num2
    }

@app.post("/multiplication")
def multiplication(num1: int, num2: int):
    return {
        "result": num1 * num2
    }
@app.post("/divide")
def devide(num1 : int,num2:int):
   if num2 == 0:
       return{
           "error":"Connot divide by zero"
       }
   return{
       "result": num1 / num2
   }