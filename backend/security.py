import os
import secrets

from sentinel import HONEYTOKEN, log_rejected_key
from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader


api_key_header = APIKeyHeader(
    name="X-Zenisky-Key",
    auto_error=False
)


def verify_api_key(
    api_key: str | None = Depends(api_key_header)
):
    expected_key = os.getenv("ZENISKY_API_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=503,
            detail="Authentication not configured"
        )

    if api_key == HONEYTOKEN or not api_key or not secrets.compare_digest(
        api_key.encode(),
        expected_key.encode()
    ):
        log_rejected_key(api_key)

        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key",
            headers={"WWW-Authenticate": "APIKey"}
        )