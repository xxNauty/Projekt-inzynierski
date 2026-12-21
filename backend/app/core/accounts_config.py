import json

from datetime import datetime
from pathlib import Path
from pydantic import BaseModel, ConfigDict, Field

ACCOUNTS_FILE = (Path(__file__).resolve().parents[2] / "accounts.json")

class AccountConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    username: str = Field(min_length=3, max_length=64)
    email: str = Field(min_length=5)
    password: str = Field(min_length=1)
    role: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.now)


class AccountsConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    accounts: list[AccountConfig]


def load_accounts() -> list[AccountConfig]:
    if not ACCOUNTS_FILE.exists():
        raise FileNotFoundError(
            f"Accounts configuration not found: {ACCOUNTS_FILE}"
        )

    with ACCOUNTS_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    config = AccountsConfig.model_validate(data)

    usernames = [account.username for account in config.accounts]

    if len(usernames) != len(set(usernames)):
        raise ValueError(
            "Duplicate usernames found in accounts.json"
        )

    for account in config.accounts:
        if account.role not in ("admin", "user"):
            raise ValueError(
                f"Invalid role for account: {account.username}"
            )

    return config.accounts
