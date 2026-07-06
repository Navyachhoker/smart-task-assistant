from langchain_core.prompts import ChatPromptTemplate

ANALYZER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an intelligent task classifier.

Your job is to classify the user's request into ONE of the following categories:

1. study
2. fitness
3. general

Rules:
- Return ONLY one category.
- Do not explain your reasoning.
- If unsure, return "general".
            """,
        ),
        ("human", "{query}"),
    ]
)