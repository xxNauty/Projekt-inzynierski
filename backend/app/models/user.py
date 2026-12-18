from datetime import datetime
from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
import enum
from sqlalchemy import Enum

class UserRole(str, enum.Enum):
    USER = "user"
    ADMIN = "admin"

# Żeby usunąć ten model:
# 1. Usuń ten plik
# 2. Usuń wpis z __init__.py
# 3. Wygeneruj migrację: `docker compose exec backend alembic revision --autogenerate -m "remove test users table"`
# 4. Zastosuj migrację: `docker compose exec backend alembic upgrade head`
# 5. Zweryfikuj usunięcie tabeli: `docker compose exec postgres psql -U honeypot -d honeypot`
# 5.1 Lista tabel: `\dt`
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    username: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False
    )

    # hash bcrypt
    password: Mapped[str] = mapped_column(
        String(255),
        unique = True,
        nullable = False
    )

    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole, name="user_role"),
        default=UserRole.USER,
        nullable = False,
    )

    is_active: Mapped[bool] = mapped_column(
        unique = False,
        nullable = False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )