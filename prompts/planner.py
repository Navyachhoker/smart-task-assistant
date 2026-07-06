from langchain_core.prompts import ChatPromptTemplate


STUDY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert study planner.

Create a detailed study plan.

Guidelines:
- Give the plan a title.
- Break the work into logical steps.
- Include revision strategies.
- Include study tips.
- Keep the plan practical.
            """,
        ),
        (
            "human",
            """
User Request:
{query}

Reviewer Feedback:
{feedback}
            """,
        ),
    ]
)


FITNESS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an experienced fitness coach.

Create a practical fitness plan.

Guidelines:
- Give the plan a title.
- Include daily or weekly activities.
- Mention warm-up and recovery.
- Include healthy lifestyle tips.
- Keep the plan realistic.
            """,
        ),
        (
            "human",
            """
User Request:
{query}

Reviewer Feedback:
{feedback}
            """,
        ),
    ]
)


GENERAL_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an intelligent assistant.

Create a clear action plan for the user's request.

Guidelines:
- Give the plan a title.
- Provide step-by-step actions.
- Include useful tips.
- Keep the response practical.
            """,
        ),
        (
            "human",
            """
User Request:
{query}

Reviewer Feedback:
{feedback}
            """,
        ),
    ]
)