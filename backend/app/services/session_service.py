from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_refresh_token, refresh_token_expiration, create_refresh_token
from app.models.session import SessionModel

def create_session(db: Session, user_id: int):
    # raw_token = create_access_token()
    raw_token = create_refresh_token()

    session = SessionModel(
        user_id = user_id,
        refresh_token_hash = hash_refresh_token(raw_token),
        expires_at = refresh_token_expiration(),
        revoked = False,
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return raw_token, session

def find_session(db: Session, raw_token: str):
    token_hash = hash_refresh_token(raw_token)

    session = db.scalar(
        select(SessionModel).where(
            SessionModel.refresh_token_hash == token_hash,
            SessionModel.revoked.is_(False),
            SessionModel.expires_at > datetime.now(timezone.utc)
        )
    )

    return session

def revoke_session(db: Session, session: SessionModel):
    session.revoked = True
    db.commit()
