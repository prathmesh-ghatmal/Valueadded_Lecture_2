
import mysql.connector  #Connect Python to MySQL
import bcrypt #Hash and verify passwords
from fastapi import FastAPI, HTTPException  # fastapi Create API application, HTTPException-Return error responses
from pydantic import BaseModel, EmailStr # BaseModel- Define request data structure, EmailStr-Validate email format

app = FastAPI()

# 1. Connect to MySQL #call get_connection(),establishes a database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="authentication",
        port=3306
    )

# 2. Create request models
class User(BaseModel):  #what information the registration API expects
    name: str
    email: EmailStr
    password: str


class Login(BaseModel): #for login what is needed
    email: EmailStr
    password: str


# 3. Registration API
@app.post("/register")
def register(user: User): #receives and validates the request data.

    conn = get_connection()
    cursor = conn.cursor()  # cursor - executes SQL queries.

    # Check if email already exists
    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (user.email.lower(),)
    )

    if cursor.fetchone(): #retrieves one matching record.
        cursor.close()
        conn.close()
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Hash the password
    hashed_password = bcrypt.hashpw(  #Creates the password hash
        user.password.encode("utf-8"),
        bcrypt.gensalt()  #Generates a random salt
    )

    # Insert user into database
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
        (user.name, user.email.lower(), hashed_password.decode("utf-8"))  #.decode("utf-8") converts the hashed bytes back into a string for MySQL storage.
    )

    #This permanently saves the inserted record in the database.
    conn.commit()

    user_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return {
        "message": "Registration successful",
        "user_id": user_id
    }


# 4. Login API
@app.post("/login")
def login(user: Login):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Find user by email
    cursor.execute(
        "SELECT * FROM users WHERE email=%s",
        (user.email.lower(),)
    )

    db_user = cursor.fetchone()

    cursor.close()
    conn.close()

    # Check whether user exists
    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    # Compare entered password with stored hash
    if not bcrypt.checkpw(
        user.password.encode("utf-8"),
        db_user["password"].encode("utf-8")
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    return {
        "message": "Login successful",
        "user": db_user["name"]
    }


# 5. Home API
@app.get("/")
def home():
    return {"message": "API is running"}
