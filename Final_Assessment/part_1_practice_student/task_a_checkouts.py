"""Practice A: implement direct-comparison and set-supported checkout reports."""

from practice_data import CHECKOUTS
from show_results import show_duplicates


def repeated_loans_scan(records):
    """Report repeated loan IDs once, in first-repeat order, using earlier records."""
    # Complete the direct-comparison method to meet Task A's reporting contract.
    raise NotImplementedError("Complete the direct-comparison checkout review.")


def repeated_loans_set(records):
    """Return the same ordered repeat report using stored set membership."""
    # Complete the set-based method to meet Task A's reporting contract.
    raise NotImplementedError("Complete the set-supported checkout review.")


def main():
    """Show both student-completed checkout reports."""
    show_duplicates("CHECKOUT REVIEW - DIRECT COMPARISON", repeated_loans_scan(CHECKOUTS))
    show_duplicates("CHECKOUT REVIEW - YOUR SET METHOD", repeated_loans_set(CHECKOUTS))


if __name__ == "__main__":
    main()

