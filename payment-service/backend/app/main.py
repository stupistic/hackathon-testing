import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import Base, engine, SessionLocal
from app.models.models import Product  # noqa: registers models with Base
from app.routes import health, metrics, products, payments, users
from app.services.metrics import increment_requests, increment_errors

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)
#changes


def _seed_products():
    db = SessionLocal()
    try:
        if db.query(Product).count() == 0:
            seeds = [
                Product(name="Widget A", price=9.99),
                Product(name="Widget B", price=19.99),
                Product(name="Gadget Pro", price=49.99),
                Product(name="Mega Bundle", price=99.99),
            ]
            db.add_all(seeds)
            db.commit()
            logger.info("Seeded initial products")
    except Exception as e:
        logger.error(f"Product seeding failed: {e}")
        db.rollback()
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Startup: creating tables")
    Base.metadata.create_all(bind=engine)
    _seed_products()
    yield
    logger.info("Shutdown")


app = FastAPI(title="Payment Service", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def request_logger(request: Request, call_next):
    start = time.perf_counter()
    increment_requests()
    logger.info(f"→ {request.method} {request.url.path}")
    try:
        response = await call_next(request)
    except Exception as exc:
        increment_errors()
        logger.error(f"Unhandled error on {request.method} {request.url.path}: {exc}")
        raise
    elapsed = (time.perf_counter() - start) * 1000
    logger.info(f"← {request.method} {request.url.path} {response.status_code} {elapsed:.1f}ms")
    return response


app.include_router(health.router)
app.include_router(metrics.router)
app.include_router(products.router)
app.include_router(payments.router)
app.include_router(users.router)


@app.get("/")
def root():
    return {"service": "payment-service", "version": "1.0.0"}
