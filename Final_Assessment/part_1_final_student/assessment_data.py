"""Controlled fictional fixtures for the Part 1 tasks."""

SCANS = [
    {"badge_id": "R204", "name": "Ari"},
    {"badge_id": "R101", "name": "Bo"},
    {"badge_id": "R204", "name": "Ari"},
    {"badge_id": "R330", "name": "Cam"},
    {"badge_id": "R101", "name": "Bo"},
    {"badge_id": "R204", "name": "Ari"},
    {"badge_id": "R415", "name": "Dee"},
    {"badge_id": "R330", "name": "Cam"},
]

GRAPH = {
    "Welcome": ["Reception", "Service"],
    "Reception": ["Welcome", "Shortcut", "Hall"],
    "Service": ["Welcome", "Hall"],
    "Shortcut": ["Reception", "Pickup"],
    "Hall": ["Reception", "Service", "Storage"],
    "Storage": ["Hall", "Pickup"],
    "Pickup": ["Shortcut", "Storage"],
    "Annex": [],
}
START = "Welcome"
GOAL = "Pickup"

PROFILE = {"account", "urgent"}
WEIGHTS = {"urgent": 3}
LIMIT = 2
RESOURCES = [
    {"id": "H04", "title": "Urgent device setup", "tags": ["urgent", "device"]},
    {"id": "H02", "title": "General account guide", "tags": ["account", "general", "documentation"]},
    {"id": "H03", "title": "Urgent account help", "tags": ["account", "urgent"]},
    {"id": "H01", "title": "Account escalation", "tags": ["account", "urgent"]},
    {"id": "H05", "title": "Broad help index", "tags": ["account", "urgent", "device", "network", "backup", "printer"]},
    {"id": "H06", "title": "Unclassified help", "tags": None},
]
