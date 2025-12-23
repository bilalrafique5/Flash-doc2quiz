from fastapi import APIRouter, HTTPException
from backend.models.user_model import UserCreate, UserLogin
from .auth_utils import create_user, authenticate_user


router=APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(user:UserCreate):
    success, msg=create_user(user.name, user.email, user.password)
    if not success:
        raise HTTPException(status_code=400, detail=msg)
    return {"message":msg}


@router.post("/login")
def login(user:UserLogin):
    success, token=authenticate_user(user.email, user.password)
    if not success:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token":token, "token_type":"bearer"}



