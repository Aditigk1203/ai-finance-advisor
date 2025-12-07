from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.auth import decode_access_token

router = APIRouter(prefix="/transactions", tags=["Transactions"])

# ✅ Simple Bearer auth (this fixes your Swagger popup issue)
security = HTTPBearer()


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> int:
    """
    Extracts the Bearer token from the Authorization header,
    decodes it, and returns the current user's ID.
    """
    token = credentials.credentials  # raw JWT (without "Bearer ")

    payload = decode_access_token(token)
    if not payload or "sub" not in payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )

    user_id = int(payload["sub"])

    user_exists = db.query(models.User.id).filter(models.User.id == user_id).first()
    if not user_exists:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    return user_id


# ✅ CREATE TRANSACTION (Income or Expense)
@router.post("/", response_model=schemas.TransactionOut)
def create_transaction(
    tx_data: schemas.TransactionCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    tx = models.Transaction(
        user_id=user_id,
        type=tx_data.type,
        amount=tx_data.amount,
        category=tx_data.category,
        description=tx_data.description,
    )

    db.add(tx)
    db.commit()
    db.refresh(tx)

    return tx


# ✅ LIST ALL TRANSACTIONS FOR CURRENT USER
@router.get("/", response_model=List[schemas.TransactionOut])
def list_transactions(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    txs = (
        db.query(models.Transaction)
        .filter(models.Transaction.user_id == user_id)
        .order_by(models.Transaction.date.desc())
        .all()
    )

    return txs


# ✅ GET SUMMARY (TOTAL INCOME, EXPENSE, NET SAVING)
@router.get("/summary", response_model=schemas.TransactionsSummary)
def get_summary(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    transactions = (
        db.query(models.Transaction)
        .filter(models.Transaction.user_id == user_id)
        .all()
    )

    total_income = sum(t.amount for t in transactions if t.type == "income")
    total_expense = sum(t.amount for t in transactions if t.type == "expense")
    net_saving = total_income - total_expense

    return schemas.TransactionsSummary(
        total_income=total_income,
        total_expense=total_expense,
        net_saving=net_saving,
    )
