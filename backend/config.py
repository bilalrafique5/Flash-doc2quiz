import os
from dotenv import load_dotenv

load_dotenv()


# MONGODB
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "flashquiz_db")
USERS_COLLECTION = os.getenv("USERS_COLLECTION", "users")


# JWT 
SECRET_KEY = os.getenv("SECRET_KEY", "yoursupersecretjwtkey1234567890")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))


# LLM/GROQ
USE_LLM = os.getenv("USE_LLM", "False") == "True"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "meta-llama/llama-guard-4-12b")


