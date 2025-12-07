# backend/app/schemas.py
from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel, EmailStr, field_validator


# -------- User Schemas --------

class UserCreate(BaseModel):
    email: EmailStr
    name: str
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    name: str
    created_at: datetime

    class Config:
        from_attributes = True  # replace orm_mode=True in Pydantic v2


# -------- Transaction Schemas --------

class TransactionBase(BaseModel):
    type: str
    amount: float
    category: str
    description: Optional[str] = None

    @field_validator("type")
    @classmethod
    def validate_type(cls, v: str) -> str:
        if v not in {"income", "expense"}:
            raise ValueError("type must be 'income' or 'expense'")
        return v


class TransactionCreate(TransactionBase):
    pass


class TransactionOut(TransactionBase):
    id: int
    date: datetime

    class Config:
        from_attributes = True


class TransactionsSummary(BaseModel):
    total_income: float
    total_expense: float
    net_saving: float
