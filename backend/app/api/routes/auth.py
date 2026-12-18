from fastapi import APIRouter, Depends, HTTPException, status, Cookie, Response, Request
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest
from app.core.security import verify_password, create_access_token
from datetime import datetime, timezone
from app.models.session import SessionModel
from app.services.session_service import create_session, find_session, revoke_session
from app.core.rate_limit import limiter
from app.services.login_history import record_login
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=['Authentication'])

@router.get("/sessions")
def list_sessions(
        user = Depends(get_current_user),
        db: Session = Depends(get_db),
):
    sessions = db.scalars(
        select(SessionModel).where(
            SessionModel.user_id == user.id,
            SessionModel.revoked.is_(False),
        )
    ).all()

    return [
        {
            "id": session.id,
            "created_at": session.created_at,
            "expires_at": session.expires_at,
        }
        for session in sessions
    ]

@router.delete("/sessions/{session_id}")
def revoke_user_session(
    session_id: int,
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    session = db.scalar(
        select(SessionModel).where(
            SessionModel.id == session_id,
            SessionModel.user_id == user.id,
        )
    )

    if session is None:
        raise HTTPException(404, "Session not found")

    session.revoked = True
    db.commit()

    return {"message": "Session revoked"}

@router.post("/login")
@limiter.limit("5/minute")
def login(
        request: Request,
        data: LoginRequest,
        db: Session = Depends(get_db)
):
    user = db.scalar(select(User).where(User.username == data.username))

    if user is None or not verify_password(data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDEN,
            detail="Account is disabled"
        )

    password_valid = True # TODO

    record_login(
        db = db,
        username = data.username,
        success = bool(user and password_valid),
        ip_address = request.client.host if request.client else None,
        user_id = user.id if user else None,
        auth_method = "password"
    )

    return {
        "message": "Zalogowano"
    }

@router.post("/refresh")
def refresh_token(
    response: Response,
    refresh_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
):
    if not refresh_token:
        raise HTTPException(401, "Missing refresh token")

    old_session = find_session(db, refresh_token)

    if old_session is None:
        raise HTTPException(401, "Invalid refresh token")

    if old_session.expires_at <= datetime.now(timezone.utc):
        revoke_session(db, old_session)
        raise HTTPException(401, "Refresh token expired")

    user = db.get(User, old_session.user_id)

    if user is None or not user.is_active:
        revoke_session(db, old_session)
        raise HTTPException(401, "User unavailable")

    # Rotacja refresh tokenu.
    revoke_session(db, old_session)
    new_refresh, _ = create_session(db, user.id)

    access, expires = create_access_token(
        user.id, user.role
    )

    response.set_cookie(
        key="refresh_token",
        value=new_refresh,
        httponly=True,
        secure=True,
        samesite="lax",
        path="/api/auth",
        max_age=30 * 24 * 60 * 60,
    )

    return {
        "access_token": access,
        "token_type": "bearer",
        "expires_in": expires,
    }


@router.post("/logout")
def logout(
    response: Response,
    refresh_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
):
    if refresh_token:
        session = find_session(db, refresh_token)
        if session:
            revoke_session(db, session)

    response.delete_cookie(
        "refresh_token",
        path="/api/auth",
    )

    return {"message": "Logged out"}
