"""Part 1 Task A: complete the two algorithm functions; presentation is supplied."""

from assessment_data import SCANS
from show_results import show_duplicates


def duplicate_badges_scan(records):
    """Return each repeated badge ID once, in first-repeat order."""
    # TODO: Implement the direct-comparison reporting contract.
    raise NotImplementedError("Complete the direct-comparison duplicate detector.")


def duplicate_badges_set(records):
    """Return the same ordered duplicate report using set membership."""
    # TODO: Implement the set-supported reporting contract.
    raise NotImplementedError("Complete the set-supported duplicate detector.")


def main():
    """Show the same useful duplicate report from both approaches."""
    show_duplicates("BADGE SCAN REVIEW - DIRECT COMPARISON", duplicate_badges_scan(SCANS))
    show_duplicates("\nBADGE SCAN REVIEW - SET-SUPPORTED", duplicate_badges_set(SCANS))
    print("An ID is reported once, when its first repeat is encountered.")
    print("Badge ID defines identity; the person's name does not.")


if __name__ == "__main__":
    main()
