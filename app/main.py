from fastapi import FastAPI
from app.routes.analyze import router as analyze_router
from app.routes.auth import router as auth_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(analyze_router)
