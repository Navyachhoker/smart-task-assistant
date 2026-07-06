from services.planner_service import review_plan


def reviewer_node(state):

    review = review_plan(
        state["query"],
        state["plan"],
    )

    retry_count = state["retry_count"]

    if not review.approved:
        retry_count += 1

    return {
        "review": review,
        "feedback": review.feedback,
        "retry_count": retry_count,
    }