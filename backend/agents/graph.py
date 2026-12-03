from langgraph.graph import StateGraph,START, END
from backend.agents.state import SupportState
from backend.agents.support_agent import generate_response

def policy_node(state: SupportState):
    result = generate_response(state["question"])

    return {
        "answer" : result["answer"],
        "sources" : result["sources"]
    }

builder = StateGraph(SupportState)
builder.add_node("policy", policy_node)

builder.add_edge(START, "policy")
builder.add_edge("policy", END)

support_graph= builder.compile()