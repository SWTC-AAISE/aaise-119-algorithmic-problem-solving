"""Supplied presentation for practice; keep output separate from algorithms."""

from console_style import print_color


def show_duplicates(title, identifiers):
    """Show a useful report of checkout IDs needing review."""
    print_color(title, "heading")
    if not identifiers:
        print("No repeated checkout IDs need review.")
    for identifier in identifiers:
        print_color("Review checkout " + identifier, "caution")
    print()


def show_route(title, route):
    """Show a connected route or a clear unavailable-route message."""
    print_color(title, "heading")
    if route is None:
        print_color("No permitted route is available.", "caution")
    else:
        print_color(" -> ".join(route), "success")
        print("Connections:", len(route) - 1)
    print()


def show_ranking(title, rows):
    """Show named reading suggestions and their bounded tag-match scores."""
    print_color(title, "heading")
    if not rows:
        print("No suggestions requested or available.")
    for row in rows:
        print_color(row["id"] + " - " + row["title"], "success")
        print(f"  Tag match: {row['score']:.3f}")
        print("  Matching tags:", ", ".join(row["matched"]) or "none")
        print("  Union weight:", row["union_weight"])
    print()

