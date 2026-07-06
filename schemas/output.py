from pydantic import BaseModel, Field
from typing import List


class TaskClassification(BaseModel):
    """
    Output of the analyzer node.
    """

    category: str = Field(
        description="Task category: study, fitness, or general"
    )


class PlanOutput(BaseModel):
    """
    Output of the planner nodes.
    """

    title: str = Field(
        description="Short title for the plan"
    )

    steps: List[str] = Field(
        description="Ordered list of actionable steps"
    )

    tips: List[str] = Field(
        description="Helpful suggestions"
    )


class ReviewOutput(BaseModel):
    """
    Output of the reviewer node.
    """

    approved: bool = Field(
        description="Whether the generated plan is acceptable"
    )

    feedback: str = Field(
        description="Reason for approval or revision"
    )
    
class FinalResponse(BaseModel):
        title: str
        steps: list[str]
        tips: list[str]
        approved: bool
        feedback: str