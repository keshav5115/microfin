from datetime import date
from decimal import Decimal as D

from app.allocation import allocate
from app.schedule import build_schedule


def schedule(kind):
    return build_schedule("12000", "12", kind, 12, "monthly", date(2027, 1, 31))


def test_flat_interest():
    rows = schedule("flat")
    assert sum(r["principal_amount"] for r in rows) == D("12000")
    assert sum(r["interest_amount"] for r in rows) == D("1440")


def test_reducing_interest():
    assert sum(r["interest_amount"] for r in schedule("reducing")) == D("794.23")


def test_month_end_due_date():
    assert schedule("flat")[0]["due_date"] == date(2027, 2, 28)


def test_payment_fills_oldest_dues_first():
    rows = [(D("1000"), D("120"))] * 12
    assert allocate(rows, D("0"), D("0"), D("1500")) == (D("1260"), D("240"), D("0"))