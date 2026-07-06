from fastapi import APIRouter

from graph.builder import graph
from schemas.request import QueryRequest
from schemas.output import FinalResponse

router = APIRouter()


@router.post(
    "/plan",
    response_model=FinalResponse,
)
def generate_plan(request: QueryRequest):

    result = graph.invoke(
        {
            "query": request.query,
            "category": "",
            "plan": None,
            "review": None,
            "feedback": "",
            "retry_count": 0,
            "final_response": "",
        }
    )

    plan = result["plan"]

    review = result["review"]

    return FinalResponse(
        title=plan.title,
        steps=plan.steps,
        tips=plan.tips,
        approved=review.approved,
        feedback=review.feedback,
    )