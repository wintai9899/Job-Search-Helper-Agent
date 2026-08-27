"""
API Dependencies
"""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from starlette import status

from src.config import WEB_USERNAME, WEB_PASSWORD

security_scheme = HTTPBasic()


def verify_credentials(credentials: HTTPBasicCredentials = Depends(security_scheme)):
    """
    Authenticate Basic Credentials

    Args:
        credentials: HTTP Basic Credentials

    Returns:
        Verified User info

    Raises:
        HTTPException: 401 if failed for authentication
    """
    if credentials.username == WEB_USERNAME and credentials.password == WEB_PASSWORD:
        return credentials.username
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Failed to Authenticate",
        headers={"WWW-Authenticate": "Basic"},
    )
