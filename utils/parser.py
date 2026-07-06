
#structured outputs used by LangChain

from typing import Literal

from pydantic import BaseModel, Field


class TaskCategory(BaseModel):
    """
    Category predicted by the analyzer.
    """

    category: Literal[
        "study",
        "fitness",
        "general",
    ] = Field(
        description="Task category."
    )


class ReviewResult(BaseModel):
    """
    Review decision.
    """

    decision: Literal[
        "approved",
        "retry",
    ] = Field(
        description="Review result."
    )