from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordBearer
from ..auth.jwt_handler import get_current_user

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="auth/login")
router=APIRouter(prefix="/quiz", tags=["Quiz"])

@router.get("/protected")
def protected_route(token:str=Depends(oauth2_scheme)):
    user=get_current_user(token)
    if not user:
        return {"error":"Invalid or expired token"}
    return {"message":f"Hello {user}, you can access the quiz"}

