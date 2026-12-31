from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

@tool
def score_case(cibil: int, enquiries: int) -> str:
    """Score a credit limit case using the CIBIL score and the number of unsecured enquiries."""
    if cibil >= 750 and enquiries <= 1:
        return "High confidence: suggest a limit increase"
    if cibil >= 700 and enquiries <= 3:
        return "Medium confidence: send to a credit officer"
    return "Low confidence: suggest a limit reduction"

tools = [score_case]
model = ChatOllama(model="llama3.2", temperature=0).bind_tools(tools)

def assistant(state: MessagesState):
    rules = ("system", "Use the scoring tool. Reply in two sentences. Use only the tool's result and do not add other factors.")
    return {"messages": [model.invoke([rules] + state["messages"])]}

graph = StateGraph(MessagesState)
graph.add_node("assistant", assistant)
graph.add_node("tools", ToolNode(tools))
graph.add_edge(START, "assistant")
graph.add_conditional_edges("assistant", tools_condition)
graph.add_edge("tools", "assistant")
app = graph.compile()

question = input("Ask: ")
result = app.invoke({"messages": [("user", question)]})
for message in result["messages"]:
    message.pretty_print()
