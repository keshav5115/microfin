from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.loan_schemas import Disbursement, InstallmentOut, LoanCreate, LoanOut, LoanTerms
from app.models import Customer, Loan, LoanInstallment
from app.schedule import build_schedule

router = APIRouter(prefix="/api/v1/loans", tags=["Loans"])


def schedule_for(terms, start: date):
    return build_schedule(
        terms.principal_amount, terms.interest_rate, terms.interest_type,
        terms.tenure, terms.repayment_frequency, start,
    )


@router.post("/preview", response_model=list[InstallmentOut])
def preview(terms: LoanTerms):
    return schedule_for(terms, date.today())


@router.post("", response_model=LoanOut, status_code=201)
def create_loan(data: LoanCreate, db: Session = Depends(get_db)):
    customer = db.get(Customer, data.customer_id)
    if customer is None:
        raise HTTPException(404, "Customer not found")
    if customer.status != "active":
        raise HTTPException(409, "Customer is not active")

    loan = Loan(**data.model_dump(), outstanding_principal=data.principal_amount, status="pending")
    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan


@router.post("/{loan_id}/disburse", response_model=LoanOut)
def disburse(loan_id: int, data: Disbursement, db: Session = Depends(get_db)):
    # Row lock stops the same loan being disbursed twice
    loan = db.get(Loan, loan_id, with_for_update=True)
    if loan is None:
        raise HTTPException(404, "Loan not found")
    if loan.status != "pending":
        raise HTTPException(409, "Only a pending loan can be disbursed")

    db.add_all(
        LoanInstallment(loan_id=loan.id, **row)
        for row in schedule_for(loan, data.disbursed_on)
    )
    loan.disbursed_on = data.disbursed_on
    loan.status = "active"
    db.commit()
    db.refresh(loan)
    return loan


@router.get("/{loan_id}/schedule", response_model=list[InstallmentOut])
def get_schedule(loan_id: int, db: Session = Depends(get_db)):
    if db.get(Loan, loan_id) is None:
        raise HTTPException(404, "Loan not found")
    return (
        db.query(LoanInstallment)
        .filter(LoanInstallment.loan_id == loan_id)
        .order_by(LoanInstallment.number)
        .all()
    )
