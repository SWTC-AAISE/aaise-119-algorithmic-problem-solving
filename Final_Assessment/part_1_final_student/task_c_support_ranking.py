"""Part 1 Task C: complete support helpers, then diagnose and repair the ranking."""

from assessment_data import RESOURCES, PROFILE, WEIGHTS, LIMIT
from assessment_support import tags_for, validate_weights, require_limit
from show_results import show_ranking


def ranking_key(row):
    """Order higher scores first, with ascending IDs for exact ties."""
    return -row["score"], row["id"]


def rank_support(resources, profile, weights, k):
    """Return weighted support suggestions; review against the declared contract."""
    require_limit(k)
    validate_weights(weights)
    profile_tags = set(profile)
    rows = []
    for resource in resources[:k]:
        resource_tags = tags_for(resource)
        matched = resource_tags & profile_tags
        union = resource_tags | profile_tags
        contributions = {}
        numerator = 0
        for tag in sorted(matched):
            weight = weights.get(tag, 1)
            contributions[tag] = weight
            numerator += weight
        denominator = 0
        for tag in sorted(profile_tags):
            denominator += weights.get(tag, 1)
        if denominator == 0:
            score = 0.0
        else:
            score = numerator / denominator
        rows.append({
            "id": resource["id"], "title": resource["title"],
            "score": score, "matched": sorted(matched),
            "contributions": contributions, "union_weight": denominator,
        })
    ordered = sorted(rows, key=ranking_key)
    return ordered[:k]


def main():
    """Show the supplied defective behavior before repair."""
    show_ranking("SUPPLIED RANKING - REVIEW REQUIRED", rank_support(RESOURCES, PROFILE, WEIGHTS, LIMIT))
    show_ranking("All candidates for a small correctness comparison", rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES)))
    print("A larger tag score indicates this rule's match, not proven support quality.")


if __name__ == "__main__":
    main()
