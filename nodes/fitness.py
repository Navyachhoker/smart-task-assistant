from prompts.planner import FITNESS_PROMPT
from services.planner_service import generate_plan


def fitness_node(state):
    """
    Generate a fitness plan.
    """

    feedback = state.get("feedback", "")

    plan = generate_plan(
        FITNESS_PROMPT,
        state["query"],
        feedback,
    )

    return {
        "plan": plan
    }