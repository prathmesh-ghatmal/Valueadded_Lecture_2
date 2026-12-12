from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app = FastAPI()
class input(BaseModel):
    name:str
    email:EmailStr
    address:str

def get_db_connection():
    return mysql.connector.connect(
        host ="localhost",
        user = "root",
        password = "root",
        database ="FASTAPI_DB"
    )

@app.get("/health")
def health():
    return {"message":"OK tested"}



@app.post("/insert")
def insert(data:input):
    conn = get_db_connection()
    cursor = conn.cursor()
    insertquery = "INSERT INTO USERS(NAME,EMAIL,ADDRESS) VALUES (%s,%s,%s);"
    cursor.execute(insertquery,(data.name,data.email,data.address))


    displayquery = "SELECT * FROM USERS WHERE EMAIL=%s"
    cursor.execute(displayquery,(data.email,))
    if cursor.fetchone is not None:
        result = cursor.fetchone()
    conn.commit()
    conn.close()
    if result is not None:
        return {"message":"INSERTED succesfully","data":result}
    return {"message":"Failed to insert"}
