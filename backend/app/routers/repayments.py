from datetime import date, datetime
from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.allocation import ZERO, allocate
from app.database import get_db
from app.models import Loan, LoanInstallment, Repayment

router = APIRouter(prefix="/api/v1/loans/{loan_id}/repayments", tags=["Repayments"])


class RepaymentCreate(BaseModel):
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


class RepaymentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    amount: Decimal
    principal_amount: Decimal
    interest_amount: Decimal
    paid_at: datetime
    status: str


def overdue_total(db: Session) -> Decimal:
    """Unpaid money on instalments due before today, across open loans."""
    open_loans = db.query(Loan.id).filter(Loan.status.in_(["active", "overdue"]))
    due = dict(
        db.query(
            LoanInstallment.loan_id,
            func.sum(LoanInstallment.principal_amount + LoanInstallment.interest_amount),
        )
        .filter(LoanInstallment.loan_id.in_(open_loans), LoanInstallment.due_date < date.today())
        .group_by(LoanInstallment.loan_id)
        .all()
    )
    paid = dict(
        db.query(Repayment.loan_id, func.sum(Repayment.amount))
        .filter(Repayment.loan_id.in_(open_loans), Repayment.status == "paid")
        .group_by(Repayment.loan_id)
        .all()
    )
    return sum((max(total - paid.get(loan_id, ZERO), ZERO) for loan_id, total in due.items()), ZERO)


@router.post("", response_model=RepaymentOut, status_code=201)
def record_repayment(loan_id: int, data: RepaymentCreate, db: Session = Depends(get_db)):
    # Row lock keeps two payments from updating the balance at once
    loan = db.get(Loan, loan_id, with_for_update=True)
    if loan is None:
        raise HTTPException(404, "Loan not found")
    if loan.status not in ("active", "overdue"):
        raise HTTPException(409, "This loan is not open for repayment")

    installments = (
        db.query(LoanInstallment.principal_amount, LoanInstallment.interest_amount)
        .filter(LoanInstallment.loan_id == loan_id)
        .order_by(LoanInstallment.number)
        .all()
    )
    principal_paid, interest_paid = (
        db.query(
            func.coalesce(func.sum(Repayment.principal_amount), 0),
            func.coalesce(func.sum(Repayment.interest_amount), 0),
        )
        .filter(Repayment.loan_id == loan_id, Repayment.status == "paid")
        .one()
    )

    principal, interest, excess = allocate(
        installments, principal_paid, interest_paid, data.amount
    )
    if excess:
        raise HTTPException(422, f"Amount is {excess} more than the total still due")

    repayment = Repayment(
        loan_id=loan_id,
        amount=data.amount,
        principal_amount=principal,
        interest_amount=interest,
    )
    db.add(repayment)
    loan.outstanding_principal -= principal

    total_due = sum(p + i for p, i in installments)
    if principal_paid + interest_paid + data.amount == total_due:
        loan.status = "closed"

    db.commit()
    db.refresh(repayment)
    return repayment


@router.get("", response_model=list[RepaymentOut])
def list_repayments(loan_id: int, db: Session = Depends(get_db)):
    if db.get(Loan, loan_id) is None:
        raise HTTPException(404, "Loan not found")
    return db.query(Repayment).filter(Repayment.loan_id == loan_id).order_by(Repayment.id).all()
