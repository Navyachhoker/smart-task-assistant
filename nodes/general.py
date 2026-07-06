from prompts.planner import GENERAL_PROMPT
from services.planner_service import generate_plan


def general_node(state):
    """
    Generate a general-purpose action plan.
    """

    feedback = state.get("feedback", "")

    plan = generate_plan(
        GENERAL_PROMPT,
        state["query"],
        feedback,
    )

    return {
        "plan": plan
    }