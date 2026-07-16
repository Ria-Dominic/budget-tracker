from datetime import datetime, date
from typing import Optional
from sqlmodel import SQLModel, Field


# ---- Users ----

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class UserCreate(SQLModel):
    """What a client sends to sign up. Plain password, never stored directly."""
    email: str
    password: str


class UserRead(SQLModel):
    """What a client gets back. No password fields, ever."""
    id: int
    email: str
    created_at: datetime


# ---- Categories ----

class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    name: str
    type: str  # "income" or "expense"


class CategoryCreate(SQLModel):
    name: str
    type: str


class CategoryRead(SQLModel):
    id: int
    name: str
    type: str


# ---- Transactions ----

class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    category_id: int = Field(foreign_key="category.id")
    amount: float
    description: str
    txn_date: date


class TransactionCreate(SQLModel):
    category_id: int
    amount: float
    description: str
    txn_date: date


class TransactionRead(SQLModel):
    id: int
    category_id: int
    amount: float
    description: str
    txn_date: date


# ---- Budgets ----

class Budget(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    category_id: int = Field(foreign_key="category.id")
    month: str  # e.g. "2026-07"
    limit_amount: float


class BudgetCreate(SQLModel):
    category_id: int
    month: str
    limit_amount: float


class BudgetRead(SQLModel):
    id: int
    category_id: int
    month: str
    limit_amount: float
