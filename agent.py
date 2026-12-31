from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    cibil: int
    enquiries: int
    confidence: str
    action: str

def score(state: State):
    if state["cibil"] >= 750 and state["enquiries"] <= 1:
        return {"confidence": "High"}
    if state["cibil"] >= 700 and state["enquiries"] <= 3:
        return {"confidence": "Medium"}
    return {"confidence": "Low"}

def route(state: State):
    return state["confidence"]

def increase(state: State):
    return {"action": "Suggest a limit increase"}

def review(state: State):
    return {"action": "Send to a credit officer"}

def reduce(state: State):
    return {"action": "Suggest a limit reduction"}

graph = StateGraph(State)
graph.add_node("score", score)
graph.add_node("increase", increase)
graph.add_node("review", review)
graph.add_node("reduce", reduce)

graph.add_edge(START, "score")
graph.add_conditional_edges("score", route, {"High": "increase", "Medium": "review", "Low": "reduce"})
graph.add_edge("increase", END)
graph.add_edge("review", END)
graph.add_edge("reduce", END)

app = graph.compile()

cibil = int(input("CIBIL score: "))
enquiries = int(input("Unsecured enquiries: "))
result = app.invoke({"cibil": cibil, "enquiries": enquiries})
print("Confidence:", result["confidence"])
print("Action:", result["action"])
