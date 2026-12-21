from datetime import datetime
from sqlalchemy import select, inspect
from sqlalchemy.orm import Session

from app.core.accounts_config import load_accounts
from app.core.security import hash_password
from app.models.user import User, UserRole

def synchronize_accounts(db: Session) -> dict:
    accounts = load_accounts()

    created = 0
    updated = 0
    unchanged = 0

    # sprawdzenie, czy tabela users istnieje i wykonanie insertu tylko wtedy gdy istnieje
    inspector = inspect(db.get_bind())

    if not inspector.has_table(User.__tablename__):
        return {
            "created": 0,
            "updated": 0,
            "unchanged": 0,
            "total": len(accounts),
            "skipped": True,
            "reason": "Tabela users nie istnieje"
        }

    try:
        for account in accounts:
            result = db.execute(
                select(User).where(
                    User.username == account.username
                )
            )

            user = result.scalar_one_or_none()

            if user is None:
                user = User(
                    username=account.username,
                    email=account.email,
                    password=hash_password(account.password),
                    role=UserRole(account.role),
                    is_active=account.is_active,
                    created_at=account.created_at
                )

                db.add(user)
                created += 1

            else:
                changed = False

                new_role = UserRole(account.role)

                if user.role != new_role:
                    user.role = new_role
                    changed = True

                if user.is_active != account.is_active:
                    user.is_active = account.is_active
                    changed = True

                if changed:
                    updated += 1
                else:
                    unchanged += 1

        db.commit()

    except Exception:
        db.rollback()
        raise

    return {
        "created": created,
        "updated": updated,
        "unchanged": unchanged,
        "total": len(accounts),
        "skipped": False,
    }
