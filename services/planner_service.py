from services.llm import llm

from prompts.analyzer import ANALYZER_PROMPT
from prompts.reviewer import REVIEWER_PROMPT

from schemas.output import (
    TaskClassification,
    PlanOutput,
    ReviewOutput,
)


def classify_task(query: str) -> TaskClassification:
    """
    Classify the user's request.
    """

    chain = ANALYZER_PROMPT | llm.with_structured_output(
        TaskClassification
    )

    return chain.invoke({"query": query})


def generate_plan(
    prompt,
    query: str,
    feedback: str = "",
) -> PlanOutput:
    """
    Generate a structured action plan using
    the supplied planner prompt.
    """

    chain = prompt | llm.with_structured_output(
        PlanOutput
    )

    return chain.invoke(
        {
            "query": query,
            "feedback": feedback,
        }
    )


def review_plan(
    query: str,
    plan: PlanOutput,
) -> ReviewOutput:
    """
    Review the generated plan.
    """

    chain = REVIEWER_PROMPT | llm.with_structured_output(
        ReviewOutput
    )

    return chain.invoke(
        {
            "query": query,
            "plan": plan,
        }
    )