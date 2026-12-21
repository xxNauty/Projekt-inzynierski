from sqlalchemy.orm import Session

from app.models.login_history import LoginHistory

def record_login(
        db: Session,
        username: str,
        success: bool,
        ip_address: str | None,
        user_id: int | None = None,
        auth_method: str = "password"
):
    entry = LoginHistory(
        user_id = user_id,
        username = username,
        success = success,
        ip_address = ip_address,
        auth_method = auth_method
    )

    db.add(entry)
    db.commit()