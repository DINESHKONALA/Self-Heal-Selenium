from rapidfuzz import fuzz


# ==========================
# FILTER TOP CANDIDATES
# ==========================
def filter_top_candidates(

        old_data,

        candidates
):

    scored_candidates = []

    for candidate in candidates:

        score = calculate_score(

            old_data,

            candidate
        )

        candidate["score"] = score

        scored_candidates.append(candidate)

    # ==========================
    # SORT DESCENDING
    # ==========================
    scored_candidates.sort(

        key=lambda x: x["score"],

        reverse=True
    )

    # ==========================
    # RETURN TOP 10
    # ==========================
    return scored_candidates[:10]


# ==========================
# CALCULATE MATCH SCORE
# ==========================
def calculate_score(

        old_data,

        candidate
):

    score = 0

    # ==========================
    # TAG MATCH
    # ==========================
    old_tag = old_data.get(
        "tag_name",
        ""
    )

    new_tag = candidate.get(
        "tag",
        ""
    )

    if old_tag == new_tag:

        score += 30

    # ==========================
    # TEXT MATCH
    # ==========================
    old_text = old_data.get(
        "text",
        ""
    )

    new_text = candidate.get(
        "text",
        ""
    )

    if old_text and new_text:

        score += (

            fuzz.ratio(
                old_text,
                new_text
            ) * 0.4
        )

    # ==========================
    # ID MATCH
    # ==========================
    old_id = old_data.get(
        "attributes",
        {}
    ).get(
        "id",
        ""
    )

    new_id = candidate.get(
        "id",
        ""
    )

    if old_id and new_id:

        score += (

            fuzz.ratio(
                old_id,
                new_id
            ) * 0.2
        )

    # ==========================
    # CLASS MATCH
    # ==========================
    old_class = old_data.get(
        "attributes",
        {}
    ).get(
        "class",
        ""
    )

    new_class = candidate.get(
        "class",
        ""
    )

    if old_class and new_class:

        score += (

            fuzz.ratio(
                old_class,
                new_class
            ) * 0.1
        )

    # ==========================
    # PLACEHOLDER MATCH
    # ==========================
    old_placeholder = old_data.get(
        "attributes",
        {}
    ).get(
        "placeholder",
        ""
    )

    new_placeholder = candidate.get(
        "placeholder",
        ""
    )

    if old_placeholder and new_placeholder:

        score += (

            fuzz.ratio(
                old_placeholder,
                new_placeholder
            ) * 0.1
        )

    # ==========================
    # RETURN FINAL SCORE
    # ==========================
    return round(score, 2)