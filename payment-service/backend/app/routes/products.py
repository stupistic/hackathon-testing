import json
import logging
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.models import Product
from app.services.cache import get_redis

logger = logging.getLogger(__name__)
router = APIRouter()

CACHE_KEY = "products_cache"
CACHE_TTL = 60


@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    redis = get_redis()
    if redis:
        try:
            cached = redis.get(CACHE_KEY)
            if cached:
                logger.info("Products served from Redis cache")
                return json.loads(cached)
        except Exception as e:
            logger.warning(f"Redis read error: {e}")

    products = db.query(Product).all()
    result = [{"id": p.id, "name": p.name, "price": p.price} for p in products]

    if redis:
        try:
            redis.setex(CACHE_KEY, CACHE_TTL, json.dumps(result))
        except Exception as e:
            logger.warning(f"Redis write error: {e}")

    return result
