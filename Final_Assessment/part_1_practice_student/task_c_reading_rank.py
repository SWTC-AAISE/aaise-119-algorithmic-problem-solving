"""Practice C: repair two defects in a supplied reading shortlist."""

from practice_data import READINGS, PROFILE, WEIGHTS
from practice_support import tags_for, validate_weights, require_limit
from show_results import show_ranking


def ranking_key(row):
    """Put higher scores first and use ascending IDs for exact ties."""
    return -row["score"], row["id"]


def rank_readings(resources, profile, weights, k):
    """Score tag fit and return up to k suggestions; the starter needs repair."""
    require_limit(k)
    validate_weights(weights)
    profile_tags = set(profile)
    rows = []
    for resource in resources[:k]:
        resource_tags = tags_for(resource)
        matched = resource_tags & profile_tags
        union = resource_tags | profile_tags
        numerator = 0
        for tag in sorted(matched):
            numerator += weights.get(tag, 1)
        denominator = 0
        for tag in sorted(profile_tags):
            denominator += weights.get(tag, 1)
        if denominator == 0:
            score = 0.0
        else:
            score = numerator / denominator
        rows.append({
            "id": resource["id"],
            "title": resource["title"],
            "score": score,
            "matched": sorted(matched),
            "union_weight": denominator,
        })
    ordered = sorted(rows, key=ranking_key)
    return ordered[:k]


def main():
    """Show the current shortlist and all scores for comparison with expectations."""
    show_ranking("READING SUGGESTIONS - TOP TWO",
                 rank_readings(READINGS, PROFILE, WEIGHTS, 2))
    show_ranking("ALL READING CANDIDATES",
                 rank_readings(READINGS, PROFILE, WEIGHTS, len(READINGS)))
    print("Tag fit does not establish teaching quality or learning success.")


if __name__ == "__main__":
    main()

