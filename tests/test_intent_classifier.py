
# # from backend.agents.intent_classifier import classify_intent


# # def test_policy_intent():
# #     result = classify_intent("How long does a refund take?")
# #     assert result == "policy"
# #     print("Policy intent test passed!")


# # def test_order_intent():
# #     result = classify_intent("Where is my order TS1001?")
# #     assert result == "order"
# #     print("Order intent test passed!")


# # def test_ticket_create_intent():
# #     result = classify_intent("My product is damaged")
# #     assert result == "ticket_create"
# #     print("Ticket creation intent test passed!")


# # def test_ticket_status_intent():
# #     result = classify_intent("What is my ticket status?")
# #     assert result == "ticket_status"
# #     print("Ticket status intent test passed!")


# # def test_escalation_intent():
# #     result = classify_intent("I want to talk to a human")
# #     assert result == "escalation"
# #     print("Escalation intent test passed!")


# # def test_empty_question():
# #     try:
# #         classify_intent("")
# #         assert False, "Expected ValueError for empty question."
# #     except ValueError:
# #         print("Empty question test passed!")


# # if __name__ == "__main__":

# #     test_policy_intent()
# #     test_order_intent()
# #     test_ticket_create_intent()
# #     test_ticket_status_intent()
# #     test_escalation_intent()
# #     test_empty_question()

# #     print("\nAll intent classifier tests passed!")

# from backend.agents.intent_classifier import classify_intent

# question = "What is the status of my order TS1001?"

# result = classify_intent(question)

# print("Question:", question)
# print("Detected Intent:", result)

# assert result == "order"

# print("Order intent test passed!")


from backend.agents.intent_classifier import classify_intent

test_cases = [
    ("What is the status of my escalation 3?", "escalation_status"),
    ("Check my escalation status", "escalation_status"),
    ("Track my escalation", "escalation_status"),
    ("I want to escalate my issue", "escalation"),
    ("I want to talk to a human agent", "escalation"),
    ("What is the status of my ticket 6?", "ticket_status"),
    ("What is the status of my order TS1001?", "order"),
]

for question, expected in test_cases:
    result = classify_intent(question)

    print(f"Question: {question}")
    print(f"Expected: {expected} | Actual: {result}")

    assert result == expected, f"Failed: {question}"

print("\nAll intent classification tests passed!")
