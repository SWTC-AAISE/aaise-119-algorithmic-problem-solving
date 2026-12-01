"""Practice A: use supplied scan behavior to guide a set-supported report."""

from practice_data import CHECKOUTS
from show_results import show_duplicates


def repeated_loans_scan(records):
    """Report repeated loan IDs once, in first-repeat order, using earlier records."""
    repeated = []
    for index in range(len(records)):
        loan_id = records[index]["loan_id"]
        for earlier_index in range(index):
            if records[earlier_index]["loan_id"] == loan_id:
                if loan_id not in repeated:
                    repeated.append(loan_id)
                break
    return repeated


def repeated_loans_set(records):
    """Return the same ordered repeat report using stored set membership."""
    # Track loan IDs already seen and loan IDs already reported.
    # Add an ID to the result only when its first repeat is encountered.
    # Return a new list; leave the records unchanged.
    raise NotImplementedError("Complete the set-supported checkout review.")


def main():
    """Show the supplied report, then the student-completed report."""
    show_duplicates("CHECKOUT REVIEW - SUPPLIED SCAN", repeated_loans_scan(CHECKOUTS))
    show_duplicates("CHECKOUT REVIEW - YOUR SET METHOD", repeated_loans_set(CHECKOUTS))


if __name__ == "__main__":
    main()

