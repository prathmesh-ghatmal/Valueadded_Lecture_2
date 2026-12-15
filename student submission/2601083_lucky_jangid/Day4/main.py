from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
app = FastAPI()

class register(BaseModel):
    username:str
    password:str
    email:str

class login(BaseModel):
    email:str
    password:str






def create_db_connection():
    return mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "root",
        database = "DAY4"
    )

@app.post("/register")
def register(user:register):
    conn = create_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT NAME  FROM USERS WHERE EMAIL=%s",(user.email,))

    if cursor.fetchone():
        return {"message":"user already registered"}

    cursor.execute("INSERT INTO USERS VALUES (%s,%s,%s)",(user.username,user.email,user.password))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message":"Account created succesfully"}


@app.post("/login")
def login(user:login):
    conn = create_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM USERS WHERE EMAIL=%s AND PASSWORD =%s",(user.email,user.password))
    if cursor.fetchone():
        return {"message":"user exist login succesfull"}
    cursor.close()
    conn.close()

    

