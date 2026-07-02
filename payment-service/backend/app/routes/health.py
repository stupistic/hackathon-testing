from fastapi import APIRouter
from app.db.database import check_db_connection
from app.services.cache import check_redis_connection

router = APIRouter()


@router.get("/health")
def health():
    db_status = check_db_connection()
    redis_status = check_redis_connection()
    overall = "healthy" if db_status == "connected" else "degraded"
    return {
        "status": overall,
        "database": db_status,
        "redis": redis_status,
    }
