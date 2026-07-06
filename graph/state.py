from typing import TypedDict

from schemas.output import (
    PlanOutput,
    ReviewOutput,
)


class AssistantState(TypedDict):
    query: str

    category: str

    plan: PlanOutput

    review: ReviewOutput

    feedback: str

    retry_count: int

    final_response: str