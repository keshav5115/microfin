from decimal import Decimal

ZERO = Decimal("0.00")


def allocate(installments, principal_paid, interest_paid, amount):
    """Split a payment across the oldest dues, interest before principal.

    installments: (principal, interest) pairs, oldest first.
    principal_paid / interest_paid: totals already received on this loan.
    """
    to_principal = to_interest = ZERO
    for principal, interest in installments:
        done = min(principal_paid, principal)
        principal_paid -= done
        principal_due = principal - done

        done = min(interest_paid, interest)
        interest_paid -= done
        interest_due = interest - done

        part = min(amount, interest_due)
        to_interest += part
        amount -= part

        part = min(amount, principal_due)
        to_principal += part
        amount -= part

    return to_principal, to_interest, amount  # last value is any excess
