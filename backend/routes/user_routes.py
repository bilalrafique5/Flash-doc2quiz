from fastapi import APIRouter, HTTPException
from bson import ObjectId
from backend.database import users_col
from backend.models.user_model import UserCreate, UserLogin
from backend.auth.auth_utils import hash_password, verify_password

router = APIRouter(prefix="/users", tags=["Users"])

# Helper to convert MongoDB document to dict
def user_helper(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"]
    }

# --------- CREATE USER ---------
@router.post("/")
def create_user_crud(user: UserCreate):
    if users_col.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="User already exists")
    hashed_pw = hash_password(user.password)
    result = users_col.insert_one({"name": user.name, "email": user.email, "password": hashed_pw})
    return {"id": str(result.inserted_id), "message": "User created successfully"}

# --------- READ ALL USERS ---------
@router.get("/")
def get_all_users():
    users = users_col.find()
    return [user_helper(u) for u in users]

# --------- READ SINGLE USER ---------
@router.get("/{user_id}")
def get_user(user_id: str):
    user = users_col.find_one({"_id": ObjectId(user_id)})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user_helper(user)

# --------- UPDATE USER ---------
@router.put("/{user_id}")
def update_user(user_id: str, user: UserCreate):
    updated_data = {"name": user.name, "email": user.email, "password": hash_password(user.password)}
    result = users_col.update_one({"_id": ObjectId(user_id)}, {"$set": updated_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User updated successfully"}

# --------- DELETE USER ---------
@router.delete("/{user_id}")
def delete_user(user_id: str):
    result = users_col.delete_one({"_id": ObjectId(user_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
