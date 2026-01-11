from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from app.services.user_service import get_user_by_email, create_user
from app.core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/register")
def register(request: RegisterRequest):
    if get_user_by_email(request.email):
        raise HTTPException(status_code=400, detail="User already exists")

    create_user(request.email, hash_password(request.password))
    return {"message": "User registered successfully"}

@router.post("/login")
def login(request: LoginRequest):
    user = get_user_by_email(request.email)

    if not user or not verify_password(request.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": user["email"]})
    return {"access_token": token, "token_type": "bearer"}
