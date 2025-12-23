# app/services/search.py

from duckduckgo_search import DDGS
from typing import List, Dict
import datetime


async def fetch_market_data(sector: str) -> List[Dict]:
    """
    Fetch real-time market/news data using DuckDuckGo.
    """

    query = f"India {sector} market news trade opportunities"
    today = datetime.date.today().isoformat()

    results = []

    with DDGS() as ddgs:
        search_results = ddgs.text(query, max_results=5)

        for r in search_results:
            results.append({
                "title": r.get("title"),
                "summary": r.get("body"),
                "source": r.get("source"),
                "date": today
            })

    if not results:
        results.append({
            "title": "No recent data found",
            "summary": "No relevant market news available currently.",
            "source": "N/A",
            "date": today
        })

    return results
