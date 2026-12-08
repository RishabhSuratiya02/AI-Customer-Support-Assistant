
import re


def classify_intent(question: str) -> str:

    if not question or not question.strip():
        raise ValueError("Customer question cannot be empty.")

    text = question.lower().strip()

    escalation_keywords = [
        "human support",
        "human agent",
        "talk to a human",
        "talk to a person",
        "speak to an agent",
        "live agent",
        "customer representative",
        "escalate"
    ]

    if any(keyword in text for keyword in escalation_keywords):
        return "escalation"

    ticket_status_keywords = [
        "ticket status",
        "status of my ticket",
        "check my ticket",
        "ticket update",
        "ticket number",
        "ticket id"
    ]

    if any(keyword in text for keyword in ticket_status_keywords):
        return "ticket_status"

    order_keywords = [
        "order status",
        "track my order",
        "track order",
        "where is my order",
        "shipping status",
        "delivery status"
    ]

    has_order_number = bool(re.search(r"\bTS\d+\b", text))

    if any(keyword in text for keyword in order_keywords) or has_order_number:
        return "order"

   
    ticket_keywords = [
        "create ticket",
        "raise a ticket",
        "open a ticket",
        "damaged product",
        "product is damaged",
        "my product is damaged",
        "broken product",
        "product is broken",
        "defective product",
        "wrong product",
        "missing item",
        "received damaged",
        "file a complaint",
        "report an issue",
        "status of ticket",
        "what is the status of ticket",

    ]


    if any(keyword in text for keyword in ticket_keywords):
        return "ticket_create"

    return "policy"
