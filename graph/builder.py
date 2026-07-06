from langgraph.graph import StateGraph, END

from graph.state import AssistantState
from graph.router import route_task
from graph.review_router import review_router

from nodes.greeting import greeting_node
from nodes.analyzer import analyzer_node
from nodes.study import study_node
from nodes.fitness import fitness_node
from nodes.general import general_node
from nodes.reviewer import reviewer_node


builder = StateGraph(AssistantState)

# ------------------------
# Add Nodes
# ------------------------

builder.add_node("greeting", greeting_node)

builder.add_node("analyzer", analyzer_node)

builder.add_node("study", study_node)

builder.add_node("fitness", fitness_node)

builder.add_node("general", general_node)

builder.add_node("reviewer", reviewer_node)

# Entry Point

builder.set_entry_point("greeting")

# Normal Edges

builder.add_edge(
    "greeting",
    "analyzer",
)

builder.add_conditional_edges(
    "analyzer",
    route_task,
    {
        "study": "study",
        "fitness": "fitness",
        "general": "general",
    },
)

builder.add_edge(
    "study",
    "reviewer",
)

builder.add_edge(
    "fitness",
    "reviewer",
)

builder.add_edge(
    "general",
    "reviewer",
)

# ------------------------
# Retry Loop
# ------------------------

builder.add_conditional_edges(
    "reviewer",
    review_router,
    {
        "study": "study",
        "fitness": "fitness",
        "general": "general",
        "end": END,
    },
)

graph = builder.compile()