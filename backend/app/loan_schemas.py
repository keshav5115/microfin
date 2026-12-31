from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class LoanTerms(BaseModel):
    principal_amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    interest_rate: Decimal = Field(ge=0, le=100, decimal_places=2)  # % per year
    interest_type: Literal["flat", "reducing"]
    tenure: int = Field(ge=1, le=730)  # number of instalments
    repayment_frequency: Literal["daily", "weekly", "monthly"]


class LoanCreate(LoanTerms):
    customer_id: int


class Disbursement(BaseModel):
    disbursed_on: date = Field(default_factory=date.today)


class LoanOut(LoanCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    outstanding_principal: Decimal
    status: str
    disbursed_on: date | None


class InstallmentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    number: int
    due_date: date
    principal_amount: Decimal
    interest_amount: Decimal
