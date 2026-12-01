"""Practice B: complete BFS; path reconstruction and presentation are supplied."""

from collections import deque
from practice_data import CENTER
from practice_support import validate_route_request
from show_results import show_route


def reconstruct_path(parents, goal):
    """Follow first parents and return a new start-to-goal route."""
    route = []
    current = goal
    while current is not None:
        route.append(current)
        current = parents[current]
    route.reverse()
    return route


def find_center_route(graph, start, goal, blocked=()):
    """Return a permitted fewest-connection route, or None if unreachable."""
    blocked_nodes = set(blocked)
    validate_route_request(graph, start, goal, blocked_nodes)
    # Return None when either endpoint is blocked.
    # Use a deque for FIFO pending work and a dictionary for first parents.
    # Record each first parent before scheduling a permitted neighbor.
    # Follow the supplied neighbor order; never overwrite a discovered parent.
    # Use reconstruct_path at the goal; return None when the queue is exhausted.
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

