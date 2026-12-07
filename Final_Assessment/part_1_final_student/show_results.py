"""Supplied human-readable reports for the Part 1 tasks."""

from console_style import print_color


def show_duplicates(title, duplicates):
    """Show each repeated badge once without dumping raw records."""
    print_color(title, "heading")
    if duplicates:
        print("Badges needing duplicate-scan review: " + ", ".join(duplicates))
    else:
        print("No repeated badges found.")


def show_route(title, path):
    """Show a usable route and hop count or a clear no-route result."""
    print_color("\n" + title, "heading")
    if path is None:
        print("No permitted route is available.")
    else:
        print(" -> ".join(path))
        print(f"Connections: {len(path) - 1}")


def show_ranking(title, rows):
    """Show named suggestions with matching features and declared scores."""
    print_color("\n" + title, "heading")
    if not rows:
        print("No recommendations displayed.")
    for place, row in enumerate(rows, 1):
        print(f"{place}. {row['title']} ({row['id']}) | Score: {row['score']:.3f}")
        matched = ", ".join(row["matched"])
        if not matched:
            matched = "none"
        print("   Matching request tags: " + matched)
