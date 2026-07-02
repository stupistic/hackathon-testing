import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.db.database import get_db
from app.models.models import Payment, Product

logger = logging.getLogger(__name__)
router = APIRouter()


class PaymentRequest(BaseModel):
    product_id: int
    amount: float


@router.post("/payment", status_code=201)
def create_payment(payload: PaymentRequest, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == payload.product_id).first()
    if not product:
        logger.warning(f"Payment rejected: product_id={payload.product_id} not found")
        raise HTTPException(status_code=404, detail="Product not found")

    payment = Payment(product_id=payload.product_id, amount=payload.amount)
    db.add(payment)
    db.commit()
    db.refresh(payment)
    logger.info(f"Payment created: id={payment.id} product_id={payment.product_id} amount={payment.amount}")
    return {"id": payment.id, "product_id": payment.product_id, "amount": payment.amount}
