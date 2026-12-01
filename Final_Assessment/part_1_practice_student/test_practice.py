"""Practice test scaffold: one completed example and short English checklists."""

from copy import deepcopy
from math import isclose
from practice_data import CHECKOUTS, CENTER, READINGS, PROFILE, WEIGHTS
from task_a_checkouts import repeated_loans_scan, repeated_loans_set
from task_b_center_routes import find_center_route, reconstruct_path
from task_c_reading_rank import rank_readings

TEST_TASK = "A"  # Select "A", "B", "C", or "ALL" after completing the relevant checks.


def test_a_empty():
    """Completed example: empty checkout records have no repeats."""
    assert repeated_loans_scan([]) == []
    assert repeated_loans_set([]) == []


def test_a_report():
    """Check ordered, unique reporting and unchanged checkout data."""
    # Both methods should report L20, L10, L30 from CHECKOUTS.
    # L20 occurs three times but appears once in the report.
    # Two records with different IDs but equal item names are not repeats.
    # Use deepcopy to keep an independent before-copy; check it remains equal.
    raise NotImplementedError("Add the checkout report checks.")


def test_b_routes():
    """Check exact routes, closure behavior and unchanged graph data."""
    # All open: Entry, Desk, Passage, Studio.
    # Passage blocked: Entry, Gallery, Hall, Studio.
    # Passage and Hall blocked: None.
    # Open Entry to Entry: ["Entry"]; blocked Entry: None.
    # Independently test reconstruct_path with this valid parent map:
    # {"Entry": None, "Desk": "Entry", "Studio": "Desk"} gives
    # ["Entry", "Desk", "Studio"] for goal="Studio"; leave that map unchanged.
    # This tiny parent-chain fixture is separate from the full CENTER graph.
    # Keep an independent before-copy and check CENTER is unchanged.
    raise NotImplementedError("Add the route checks.")


def test_c_scores():
    """Check candidates, independent arithmetic, exact ties and limits."""
    # Top two IDs must be P10 then P40.
    # In the all-candidate result, P30 scores 3/4, not 1.
    # Use isclose(actual_score, 0.75), rather than comparing formatted output.
    # Reverse the input order and check the top-two tie remains P10 then P40.
    # k=0 returns []; verify source resources/profile/weights remain unchanged.
    raise NotImplementedError("Add the shortlist checks.")


def main():
    """Run the selected task checks without calling unfinished tasks."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty()
        test_a_report()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes()
    if TEST_TASK in ("C", "ALL"):
        test_c_scores()
    print("Selected practice checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()

