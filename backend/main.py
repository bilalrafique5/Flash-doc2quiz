from fastapi import FastAPI
from backend.auth.auth_routes import router as auth_router
from backend.routes.quiz_routes import router as quiz_router

app = FastAPI(title="FlashQuiz+ API")

app.include_router(auth_router)
app.include_router(quiz_router)
