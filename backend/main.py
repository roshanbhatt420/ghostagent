from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr

app = FastAPI(title="Agentic Tester Target API")

# Mock Database
db = {
    "users": {}  # Stores email: password
}

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# --- REGISTRATION ENDPOINT ---
@app.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(user: UserCreate):
    if len(user.password) < 8:
        raise HTTPException(
            status_code=400, 
            detail="Password is too short. Must be at least 8 characters."
        )
    
    # Save to mock DB
    db["users"][user.email] = user.password
    
    return {"message": "User created successfully", "email": user.email}

# --- LOGIN ENDPOINT ---
@app.post("/login")
async def login(credentials: LoginRequest):
    # Check if user exists
    if credentials.email not in db["users"]:
        raise HTTPException(
            status_code=404, 
            detail="User not found. Please register first."
        )
    
    # Check if password matches
    if db["users"][credentials.email] != credentials.password:
        raise HTTPException(
            status_code=401, 
            detail="Invalid password."
        )
    
    return {
        "message": "Login successful",
        "token": "mock-session-token-12345"
    }

