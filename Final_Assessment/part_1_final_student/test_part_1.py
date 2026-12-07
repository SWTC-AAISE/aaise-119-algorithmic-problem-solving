"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy
from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "A"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []
    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)
    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""
    # Suggested: 4-6 logical test cases; combine assertions as useful.
    raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""
    # Suggested: 3 logical test cases; combine assertions as useful.
    raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""
    # Suggested: 6-8 logical test cases; combine assertions as useful.
    raise NotImplementedError("Complete these tests using the task contracts and practice.")


def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()
