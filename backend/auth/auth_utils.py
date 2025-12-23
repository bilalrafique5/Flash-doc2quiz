from passlib.context import CryptContext
from backend.database import users_col
from backend.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
import jwt
from datetime import datetime, timedelta



# Pasword hashing

pwd_context=CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    password = password[:72]  # truncate to 72 characters
    return pwd_context.hash(password)



def verify_password(password, hashed):
    return pwd_context.verify(password, hashed)


# JWT token functions

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    token=jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return token


def decode_access_token(token:str):
    try:
        payload=jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None
    
    
# User CRUD function

def create_user(name, email, password):
    if users_col.find_one({"email":email}):
        return False, "User ALready exists"
    hashed=hash_password(password)
    users_col.insert_one({"name":name,"email":email, "password":hashed})
    return True, "User created successfully"


def authenticate_user(email, password):
    user=users_col.find_one({"email":email})
    if user and verify_password(password, user["password"]):
        token=create_access_token({"sub":email})
        return True, token
    return False, None


    
    