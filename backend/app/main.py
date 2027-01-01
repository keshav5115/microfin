
from datetime import date, datetime, time, timedelta

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import engine, Base, get_db
from app.models import Customer, Loan, Repayment

# Initialize database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MicroFin API",
    description="Microfinance Management System Backend",
    version="1.0.0"
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


from app.routers import customers, loans, repayments
from app.routers.repayments import overdue_total

app.include_router(repayments.router)

app.include_router(customers.router)
app.include_router(loans.router)

@app.get("/")
def root():
    return {
        "message": "Welcome to MicroFin API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "MicroFin API"
    }


@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):

    db.execute(func.now().select())

    return {
        "status": "healthy",
        "database": "PostgreSQL",
        "connection": "successful"
    }


@app.get("/api/v1/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db)):

    total_customers = (
        db.query(func.count(Customer.id)).scalar() or 0
    )

    active_loans = (
        db.query(func.count(Loan.id))
        .filter(Loan.status == "active")
        .scalar() or 0
    )

    outstanding_amount = (
        db.query(func.coalesce(func.sum(Loan.outstanding_principal), 0))
        .filter(Loan.status == "active")
        .scalar()
    )

    

    today = date.today()

    start_of_day = datetime.combine(today, time.min)
    start_of_tomorrow = start_of_day + timedelta(days=1)

    collections_today = (
        db.query(func.coalesce(func.sum(Repayment.amount), 0))
        .filter(
            Repayment.status == "paid",
            Repayment.paid_at >= start_of_day,
            Repayment.paid_at < start_of_tomorrow
        )
        .scalar()
    )

    return {
        "total_customers": total_customers,
        "active_loans": active_loans,
        "outstanding_amount": float(outstanding_amount),
        "overdue_amount": float(overdue_total(db)),
        "collections_today": float(collections_today),
                "total_disbursed": float(
            db.query(func.coalesce(func.sum(Loan.principal_amount), 0))
            .filter(Loan.status.in_(["active", "overdue", "closed"]))
            .scalar()
        ),
        "repaid_principal": float(
            db.query(func.coalesce(func.sum(Repayment.principal_amount), 0))
            .filter(Repayment.status == "paid")
            .scalar()
        ),
    }
