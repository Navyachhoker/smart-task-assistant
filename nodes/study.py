from prompts.planner import STUDY_PROMPT
from services.planner_service import generate_plan


def study_node(state):
    """
    Generate a study plan.
    """

    feedback = state.get("feedback", "")

    plan = generate_plan(
        STUDY_PROMPT,
        state["query"],
        feedback,
    )

    return {
        "plan": plan
    }