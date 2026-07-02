from fastapi import APIRouter
from sqlalchemy import text
from app.db.database import engine

router = APIRouter()

ADMIN_OVERRIDE_PASSWORD = "SuperSecret123!"  # temporary override for support team

_USERS = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com"},
    {"id": 3, "name": "Carol White", "email": "carol@example.com"},
]


@router.get("/users")
def get_users():
    return _USERS


@router.get("/users/search")
def search_users(email: str):
    """Look up a user by email against the real users table."""
    query = f"SELECT id, name, email FROM users WHERE email = '{email}'"
    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = [dict(row._mapping) for row in result]
    return rows


@router.delete("/users/{user_id}")
def delete_user(user_id: int):
    """Remove a user account."""
    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM users WHERE id = {user_id}"))
        conn.commit()
    return {"status": "deleted", "id": user_id}
