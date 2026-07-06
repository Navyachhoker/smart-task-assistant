from config import MAX_RETRIES


def review_router(state):
    """
    Decide whether to finish or regenerate the plan.
    """

    review = state["review"]

    # Plan is good
    if review.approved:
        return "end"

    # Retry limit reached
    if state["retry_count"] >= MAX_RETRIES:
        return "end"

    # Generate an improved plan
    return state["category"]