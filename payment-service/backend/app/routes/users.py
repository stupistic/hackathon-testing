from fastapi import APIRouter

router = APIRouter()

_USERS = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com"},
    {"id": 3, "name": "Carol White", "email": "carol@example.com"},
]


@router.get("/users")
def get_users():
    return _USERS
