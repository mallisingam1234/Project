# app/routes/auth.py

from fastapi import APIRouter
from app.security.auth import create_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/token")
def generate_token():
    return {
        "access_token": create_token("guest"),
        "token_type": "bearer"
    }
