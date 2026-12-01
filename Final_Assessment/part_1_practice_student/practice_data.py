"""Small fictional fixtures for the ungraded Part 1 rehearsal."""

CHECKOUTS = [
    {"loan_id": "L10", "item": "Camera"},
    {"loan_id": "L20", "item": "Microphone"},
    {"loan_id": "L20", "item": "Microphone"},
    {"loan_id": "L30", "item": "Tripod"},
    {"loan_id": "L10", "item": "Camera kit"},
    {"loan_id": "L20", "item": "Microphone"},
    {"loan_id": "L30", "item": "Tripod"},
]

CENTER = {
    "Entry": ["Desk", "Gallery"],
    "Desk": ["Entry", "Passage"],
    "Gallery": ["Entry", "Hall"],
    "Passage": ["Desk", "Studio"],
    "Hall": ["Gallery", "Studio"],
    "Studio": ["Passage", "Hall"],
    "Annex": [],
}

READINGS = [
    {"id": "P30", "title": "Python starter toolkit", "tags": ["python", "beginner", "tools"]},
    {"id": "P20", "title": "Python language reference", "tags": ["python"]},
    {"id": "P10", "title": "First Python steps", "tags": ["python", "beginner"]},
    {"id": "P40", "title": "Beginner Python practice", "tags": ["beginner", "python"]},
]
PROFILE = ["python", "beginner"]
WEIGHTS = {"beginner": 2}

