# app/security/rate_limit.py

import time
from fastapi import Request, HTTPException, status
from app.core.config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW

# In-memory store: {client_id: [timestamps]}
request_store = {}


def rate_limiter(request: Request):
    client_ip = request.client.host
    current_time = time.time()

    if client_ip not in request_store:
        request_store[client_ip] = []

    # Remove expired timestamps
    request_store[client_ip] = [
        t for t in request_store[client_ip]
        if current_time - t < RATE_LIMIT_WINDOW
    ]

    if len(request_store[client_ip]) >= RATE_LIMIT_REQUESTS:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Try again later."
        )

    request_store[client_ip].append(current_time)
