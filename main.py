
# from fastapi import FastAPI, HTTPException
# from db import get_db_connection

# app = FastAPI()

# # Your existing endpoint
# @app.get("/home")
# def home():
#     return {"message": "hello from here"}

# @app.post("/login")
# def login():
#     pass


# # Database connection endpoint
# @app.get("/db-check")
# def database_check():

#     connection = None
#     cursor = None

#     try:
#         connection = get_db_connection()

#         cursor = connection.cursor()

#         cursor.execute("SELECT DATABASE()")

#         result = cursor.fetchone()

#         return {
#             "status": "success",
#             "message": "MySQL connected successfully!",
#             "database": result[0]
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

#     finally:
#         if cursor:
#             cursor.close()

#         if connection and connection.is_connected():
#             connection.close()


from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]
app = FastAPI()

# api for checking if the api is working or not
@app.get("/")
def greet():
    return {
            "result": "Welcome to Day 03"
        }

# Database connection checking
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="saurav@55",
    database="student"
)
print("Database connected successfully!!!!")

cursor = connection.cursor()

query = """
INSERT INTO students (name, email, course)
VALUES (%s, %s, %s)
"""

values = ("saurav", "saurav@gmail.com", "MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")

@app.post("/login")
def login(email: str):
    cursor = connection.cursor()
    query = "SELECT * FROM students WHERE email = %s"
    values = ("saurav", "saurav@gmail.com", "MCA")
    cursor.execute(query, values)
    result = cursor.fetchone()
    cursor.close()
    if result:
        return {
            "message": "Login successful"
        }
    else:
        return {
            "message": "Email does not exist"
        }

