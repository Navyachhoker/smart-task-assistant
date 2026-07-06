from services.planner_service import classify_task


def analyzer_node(state):
    """
    Analyze the user's query and determine
    which planner should handle it.
    """

    result = classify_task(state["query"])

    print(f"\nDetected Category : {result.category}")

    return {
        "category": result.category
    }