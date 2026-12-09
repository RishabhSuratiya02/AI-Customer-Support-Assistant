# from backend.agents.graph import support_graph

# def test_support_graph():
#     initial_state = {
#         "question":"How long does a refund take?"
#     }

#     result = support_graph.invoke(initial_state)
    
#     print("\nCustomer Question:")
#     print(initial_state["question"])

#     print("\nAI Answer:")
#     print(result["answer"])

#     print("\nSources:")
#     for source in result.get("sources", []):
#         print(source)

#     assert result.get("answer"), "Graph did not generate an answer."

#     print("\nGraph test completed successfully!")


# if __name__ == "__main__":
#     test_support_graph()
 


from backend.agents.graph import support_graph


def test_policy_flow():

    result = support_graph.invoke({
        "question": "How long does a refund take?"
    })

    print("\nPolicy Question:")
    print("How long does a refund take?")

    print("\nAI Answer:")
    print(result["answer"])

    print("\nSources:")
    for source in result.get("sources", []):
        print(source)

    assert result["intent"] == "policy"
    assert result["answer"]

    print("\nPolicy flow test passed!")


def test_order_flow():

    result = support_graph.invoke({
        "question": "Where is my order TS1001?",
        "customer_email": "rishabh@gmail.com"
    })

    print("\nOrder Question:")
    print("Where is my order TS1001?")

    print("\nAI Answer:")
    print(result["answer"])

    assert result["intent"] == "order"
    assert result["order_result"]["success"] is True
    assert result["order_result"]["order"]["order_number"] == "TS1001"

    print("\nOrder flow test passed!")


def test_order_missing_email():

    result = support_graph.invoke({
        "question": "Where is my order TS1001?"
    })

    print("\nMissing Email Test:")
    print(result["answer"])

    assert result["intent"] == "order"
    assert "email" in result["answer"].lower()

    print("\nMissing email test passed!")


def test_ticket_missing_email():

    result = support_graph.invoke({
        "question": "My product is damaged"
    })

    print("\nTicket Missing Email Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_create"
    assert "email" in result["answer"].lower()
    assert "ticket_result" not in result

    print("\nTicket missing email test passed!")


def test_ticket_confirmation():

    result = support_graph.invoke({
        "question": "My product is damaged",
        "customer_email": "rishabh@gmail.com",
        "ticket_subject": "Damaged Product",
        "ticket_description": "I received a damaged wireless headphone.",
        "ticket_priority": "high"
    })

    print("\nTicket Confirmation Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_create"
    assert "confirm" in result["answer"].lower()
    assert "ticket_result" not in result

    print("\nTicket confirmation test passed!")


def test_ticket_creation():

    result = support_graph.invoke({
        "question": "My product is damaged",
        "customer_email": "rishabh@gmail.com",
        "ticket_subject": "Damaged Product",
        "ticket_description": "I received a damaged wireless headphone.",
        "ticket_priority": "high",
        "ticket_confirmed": True
    })

    print("\nTicket Creation Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_create"
    assert result["ticket_result"]["success"] is True
    assert result["ticket_result"]["ticket"]["status"] == "open"
    assert result["ticket_id"] > 0

    print("\nTicket creation test passed!")

def test_ticket_status_missing_id():

    result = support_graph.invoke({
        "question": "Check my ticket status"
    })

    print("\nTicket Status Missing ID Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_status"
    assert "ticket id" in result["answer"].lower()

    print("\nTicket status missing ID test passed!")


def test_ticket_status_missing_email():

    result = support_graph.invoke({
        "question": "Check ticket id 2"
    })

    print("\nTicket Status Missing Email Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_status"
    assert "email" in result["answer"].lower()

    print("\nTicket status missing email test passed!")


def test_ticket_status_success():

    result = support_graph.invoke({
        "question": "Check ticket id 2",
        "customer_email": "rishabh@gmail.com"
    })

    print("\nTicket Status Success Test:")
    print(result["answer"])

    assert result["intent"] == "ticket_status"
    assert result["ticket_result"]["success"] is True
    assert result["ticket_id"] == 2

    print("\nTicket status success test passed!")


    # 10. Escalation - Missing Email
def test_escalation_missing_email():

    result = support_graph.invoke({
        "question": "I want to talk to a human agent"
    })

    print("\nEscalation Missing Email Test:")
    print(result["answer"])

    assert result["intent"] == "escalation"
    assert "email" in result["answer"].lower()
    assert "escalation_result" not in result

    print("\nEscalation missing email test passed!")


# 11. Escalation - Missing Description
def test_escalation_missing_description():

    result = support_graph.invoke({
        "question": "I want to talk to a human agent",
        "customer_email": "rishabh@gmail.com"
    })

    print("\nEscalation Missing Description Test:")
    print(result["answer"])

    assert result["intent"] == "escalation"
    assert "describe" in result["answer"].lower()
    assert "escalation_result" not in result

    print("\nEscalation missing description test passed!")


# 12. Escalation - Confirmation Required
def test_escalation_confirmation():

    result = support_graph.invoke({
        "question": "I want to talk to a human agent",
        "customer_email": "rishabh@gmail.com",
        "escalation_reason": "Product issue",
        "escalation_description": "My headphones are not working.",
        "escalation_priority": "high"
    })

    print("\nEscalation Confirmation Test:")
    print(result["answer"])

    assert result["intent"] == "escalation"
    assert "confirm" in result["answer"].lower()
    assert "escalation_result" not in result

    print("\nEscalation confirmation test passed!")


# 13. Escalation - Confirmed
def test_escalation_creation():

    result = support_graph.invoke({
        "question": "I want to talk to a human agent",
        "customer_email": "rishabh@gmail.com",
        "escalation_reason": "Product issue",
        "escalation_description": "My headphones are not working.",
        "escalation_priority": "high",
        "escalation_confirmed": True
    })

    print("\nEscalation Creation Test:")
    print(result["answer"])

    assert result["intent"] == "escalation"
    assert result["escalation_result"]["success"] is True
    assert result["escalation_id"] > 0
    assert result["escalation_result"]["escalation"]["status"] == "pending"

    print("\nEscalation creation test passed!")


if __name__ == "__main__":

    test_policy_flow()
    test_order_flow()
    test_order_missing_email()

    test_ticket_missing_email()
    test_ticket_confirmation()
    test_ticket_creation()

    test_ticket_status_missing_id()
    test_ticket_status_missing_email()
    test_ticket_status_success()

    test_escalation_missing_email()
    test_escalation_missing_description()
    test_escalation_confirmation()
    test_escalation_creation()

    print("\nAll graph tests passed!")
