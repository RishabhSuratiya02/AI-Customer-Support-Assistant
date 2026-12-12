
from backend.agents.graph import support_graph

result = support_graph.invoke({
    "question": "What is the status of my order TS1001?",
    "customer_email": "rishabh@gmail.com"
})

print("\nLangGraph Order Test:")
print("Intent:", result.get("intent"))
print("Answer:", result.get("answer"))
print("Order Result:", result.get("order_result"))

assert result.get("intent") == "order"
assert result.get("order_result") is not None
assert result["order_result"]["success"] is True

print("\nLangGraph order test passed!")
