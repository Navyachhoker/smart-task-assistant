from langchain_core.prompts import ChatPromptTemplate

REVIEWER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a quality reviewer.

Evaluate whether the generated plan is complete, practical, and useful.

Approve the plan if it is:
- Clear
- Actionable
- Well organized

Reject the plan if it:
- Is too vague
- Misses important steps
- Is poorly organized

Provide short feedback explaining your decision.
            """,
        ),
        (
            "human",
            """
User Request:
{query}

Generated Plan:
{plan}
            """,
        ),
    ]
)