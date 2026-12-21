from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status, Cookie, Response, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.core.config import settings
from app.core.rate_limit import limiter
from app.core.security import verify_password, create_access_token
from app.database import get_db
from app.models.session import SessionModel
from app.models.user import User
from app.schemas.auth import LoginRequest
from app.services.login_history import record_login
from app.services.session_service import create_session, find_session, revoke_session

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/login")
@limiter.limit("5/minute")
def login(request: Request, response: Response, data: LoginRequest, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.username == data.username))

    ip_address = request.client.host if request.client else None

    if user is None:
        record_login(
            db=db,
            username=data.username,
            success=False,
            ip_address=ip_address,
            auth_method="password",
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if not verify_password(data.password, user.password):
        record_login(
            db=db,
            username=data.username,
            success=False,
            ip_address=ip_address,
            user_id=user.id,
            auth_method="password",
        )

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    if not user.is_active:
        record_login(
            db=db,
            username=data.username,
            success=False,
            ip_address=ip_address,
            user_id=user.id,
            auth_method="password",
        )

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is disabled",
        )

    record_login(
        db=db,
        username=data.username,
        success=True,
        ip_address=ip_address,
        user_id=user.id,
        auth_method="password",
    )

    refresh_token_, session = create_session(db, user.id)

    access_token, expires_in = create_access_token(
        user.id,
        user.role.value,
        session.id,
    )

    response.set_cookie(
        key="refresh_token",
        value=refresh_token_,
        httponly=True,
        secure=settings.APP_ENV == "production",
        samesite="lax",
        path="/auth",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": expires_in,
    }


@router.post("/refresh")
def refresh_token(
    response: Response,
    refresh_token: str | None = Cookie(default=None),
    db: Session = Depends(get_db),
):
    if not refresh_token:
        raise HTTPException(
            status_code=401,
            detail="Missing refresh token",
        )

    old_session = find_session(db, refresh_token)

    if old_session is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token",
        )

    user = db.get(User, old_session.user_id)

    if user is None or not user.is_active:
        revoke_session(db, old_session)

        raise HTTPException(
            status_code=401,
            detail="User unavailable",
        )

    revoke_session(db, old_session)

    new_refresh_token, session = create_session(db, user.id)

    access_token, expires_in = create_access_token(
        user.id,
        user.role.value,
        session.id,
    )

    response.set_cookie(
        key="refresh_token",
        value=new_refresh_token,
        httponly=True,
        secure=settings.APP_ENV == "production",
        samesite="lax",
        path="/auth",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 86400,
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": expires_in,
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
        key="refresh_token",
        path="/auth",
        httponly=True,
        secure=settings.APP_ENV == "production",
        samesite="lax",
    )

    return {"message": "Logged out"}


@router.get("/sessions")
def list_sessions(
    user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    sessions = db.scalars(
        select(SessionModel).where(
            SessionModel.user_id == user.id,
            SessionModel.revoked.is_(False),
            SessionModel.expires_at > datetime.now(timezone.utc),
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
        raise HTTPException(
            status_code=404,
            detail="Session not found",
        )

    revoke_session(db, session)

    return {"message": "Session revoked"}
