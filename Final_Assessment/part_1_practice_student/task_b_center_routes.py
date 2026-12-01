"""Practice B: implement BFS and path reconstruction; presentation is supplied."""

from collections import deque
from practice_data import CENTER
from practice_support import validate_route_request
from show_results import show_route


def reconstruct_path(parents, goal):
    """Return a new start-to-goal route from a valid first-parent chain."""
    # Meet Task B's reconstruction contract without changing the parent dictionary.
    raise NotImplementedError("Complete first-parent route reconstruction.")


def find_center_route(graph, start, goal, blocked=()):
    """Return a permitted fewest-connection route, or None if unreachable."""
    blocked_nodes = set(blocked)
    validate_route_request(graph, start, goal, blocked_nodes)
    # Complete BFS to meet Task B's route and closure contract.
    raise NotImplementedError("Complete the center's BFS route finder.")


def main():
    """Show the ordinary route, an alternative route and no available route."""
    show_route("COMMUNITY CENTER - ALL OPEN", find_center_route(CENTER, "Entry", "Studio"))
    show_route("Passage closed", find_center_route(CENTER, "Entry", "Studio", ["Passage"]))
    show_route("Both approaches closed",
               find_center_route(CENTER, "Entry", "Studio", ["Passage", "Hall"]))
    print("This map describes connections, not walking times.")


if __name__ == "__main__":
    main()

