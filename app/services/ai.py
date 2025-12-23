from google import genai
from typing import List, Dict
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def generate_market_analysis(sector: str, market_data: List[Dict]) -> str:
    context = ""
    for item in market_data:
        context += (
            f"Title: {item.get('title')}\n"
            f"Summary: {item.get('summary')}\n"
            f"Source: {item.get('source')}\n\n"
        )

    prompt = f"""
You are a financial market analyst.

Analyze the Indian "{sector}" sector and produce a MARKDOWN report with:
1. Sector Overview
2. Recent Market Trends
3. Trade Opportunities
4. Risks & Challenges
5. Outlook

Market Data:
{context}
"""

    response = client.models.generate_content(
        model="models/gemini-flash-latest",  # ✅ FREE TIER
        contents=prompt
    )

    return response.text
