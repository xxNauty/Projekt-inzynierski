import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.core.security import decode_access_token

bearer_scheme = HTTPBearer()

def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
        db: Session = Depends(get_db)
):
    try:
        payload = decode_access_token(credentials.credentials)
        user_id = int(payload["sub"])
    except (jwt.InvalidTokenError, KeyError, ValueError):
        raise HTTPException(401, "Invalid access token")

    user = db.get(User, user_id)

    if user is None or not user.is_active:
        raise HTTPException(401, "User unavailable")

    return user

def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin" and getattr(user.role, "value", None) != "admin":
        raise HTTPException(403, "Administrator required")

    return user

# przykładowe zastosowanie zabezpieczenia "admin only"
"""
@router.get("/admin-only")
def admin_endpoint(admin=Depends(require_admin)):
    return {"message": "Administrator access granted"}
"""