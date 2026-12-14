from typing import Annotated
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.core.security import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]) -> dict:
    try:
        payload = decode_access_token(token)
        return {
            "user_id": payload["sub"],
            "agency_id": payload["agency_id"],
            "role": payload["role"],
        }
    except (ValueError, KeyError):
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

CurrentUser = Annotated[dict, Depends(get_current_user)]

def require_admin(user: CurrentUser) -> dict:
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

AdminUser = Annotated[dict, Depends(require_admin)]

