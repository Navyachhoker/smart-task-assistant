def route_task(state):
    

    category = state["category"].lower()

    if category == "study":
        return "study"

    if category == "fitness":
        return "fitness"

    return "general"