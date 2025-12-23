# app/routes/analyze.py

from fastapi import APIRouter, Depends, Request, HTTPException
from app.services.search import fetch_market_data
from app.services.ai import generate_market_analysis
from app.security.auth import verify_token
from app.security.rate_limit import rate_limiter
import traceback

router = APIRouter(
    prefix="/analyze",
    tags=["Market Analysis"]
)

@router.get("/{sector}")
async def analyze_sector(
    sector: str,
    request: Request,                 # ✅ FastAPI Request
    user=Depends(verify_token),
    _=Depends(rate_limiter)
):
    try:
        market_data = await fetch_market_data(sector)
        analysis = generate_market_analysis(sector, market_data)

        return {
            "user": user["sub"],
            "sector": sector,
            "report": analysis
        }

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
