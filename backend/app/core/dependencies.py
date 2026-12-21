import jwt

from datetime import datetime, timezone
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.database import get_db
from app.models.session import SessionModel
from app.models.user import User

bearer_scheme = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme), db: Session = Depends(get_db)):
    try:
        payload = decode_access_token(credentials.credentials)

        user_id = int(payload["sub"])
        session_id = int(payload["sid"])

    except (jwt.InvalidTokenError, KeyError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid access token",
        )

    user = db.get(User, user_id)

    if user is None or not user.is_active:
        raise HTTPException(
            status_code=401,
            detail="User unavailable",
        )

    session = db.get(SessionModel, session_id)

    if session is None or session.user_id != user.id or session.revoked or session.expires_at <= datetime.now(timezone.utc):
        raise HTTPException(
            status_code=401,
            detail="Session expired or revoked",
        )

    return user

def require_admin(user: User = Depends(get_current_user)):
    if user.role != "admin" and getattr(user.role, "value", None) != "admin":
        raise HTTPException(
            status_code=403,
            detail="Administrator required",
        )

    return user

# przykładowe zastosowanie zabezpieczenia "admin only"
"""
@router.get("/admin-only")
def admin_endpoint(admin=Depends(require_admin)):
    return {"message": "Administrator access granted"}
"""