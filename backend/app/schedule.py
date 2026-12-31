from calendar import monthrange
from datetime import date, timedelta
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal

PERIODS_PER_YEAR = {"daily": 365, "weekly": 52, "monthly": 12}
PAISA = Decimal("0.01")


def money(value: Decimal) -> Decimal:
    return value.quantize(PAISA, ROUND_HALF_UP)


def due_date(start: date, frequency: str, number: int) -> date:
    if frequency == "daily":
        return start + timedelta(days=number)
    if frequency == "weekly":
        return start + timedelta(weeks=number)
    year, month = divmod(start.month - 1 + number, 12)
    year, month = start.year + year, month + 1
    return date(year, month, min(start.day, monthrange(year, month)[1]))


def build_schedule(principal, annual_rate, interest_type, tenure, frequency, start):
    periods = PERIODS_PER_YEAR[frequency]
    rate = Decimal(annual_rate) / 100 / periods
    balance = principal = Decimal(principal)

    if interest_type == "flat":
        total_interest = money(principal * Decimal(annual_rate) / 100 * tenure / periods)
        principal_part = (principal / tenure).quantize(PAISA, ROUND_DOWN)
        interest_part = (total_interest / tenure).quantize(PAISA, ROUND_DOWN)
    elif rate:
        emi = money(principal * rate / (1 - (1 + rate) ** -tenure))
    else:
        emi = money(principal / tenure)

    rows = []
    for number in range(1, tenure + 1):
        last = number == tenure
        if interest_type == "flat":
            interest = total_interest - interest_part * (tenure - 1) if last else interest_part
            part = balance if last else principal_part
        else:
            interest = money(balance * rate)
            part = balance if last else min(emi - interest, balance)
        balance -= part
        rows.append({
            "number": number,
            "due_date": due_date(start, frequency, number),
            "principal_amount": part,
            "interest_amount": interest,
        })
    return rows
