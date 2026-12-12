
import re

from langgraph.graph import StateGraph, START, END

from backend.agents.state import SupportState
from backend.agents.support_agent import generate_response
from backend.agents.intent_classifier import classify_intent

from backend.tools.order_tools import get_order_details

from backend.tools.ticket_tools import create_ticket
from backend.tools.ticket_tools import get_ticket_status

from backend.tools.escalation_tools import create_escalation, get_escalation_status



def intent_node(state: SupportState):

    if (
        state.get("ticket_confirmed") is True
        and state.get("ticket_subject")
        and state.get("ticket_description")
    ):
        return {
            "intent": "ticket_create"
        }

    if (
        state.get("escalation_confirmed") is True
        and state.get("escalation_reason")
        and state.get("escalation_description")
    ):
        return {
            "intent": "escalation"
        }

    # Normal intent classification
    intent = classify_intent(state["question"])

    return {
        "intent": intent
    }



def policy_node(state: SupportState):

    result = generate_response(state["question"])

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }



def order_node(state: SupportState):

    question = state["question"]

    # Always extract order number from current request first
    match = re.search(r"\bTS\d+\b", question, re.IGNORECASE)

    order_number = (
        match.group(0).upper()
        if match
        else state.get("order_number")
    )

    # Always extract email from current request first
    email_match = re.search(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        question
    )

    customer_email = (
        email_match.group(0)
        if email_match
        else state.get("customer_email")
    )

    # Clear previous order data on every new lookup
    clear_previous = {
        "order_result": None,
        "order": None
    }

    if not order_number:
        return {
            **clear_previous,
            "answer": "Please provide your order number to check your order status."
        }

    if not customer_email:
        return {
            **clear_previous,
            "answer": "Please provide your registered email address for order verification."
        }

    result = get_order_details(
        order_number=order_number,
        customer_email=customer_email
    )

    if not result["success"]:
        return {
            **clear_previous,
            "order_number": order_number,
            "customer_email": customer_email,
            "answer": result["message"]
        }

    order = result["order"]

    answer = (
        f"Hello {order['customer_name']}!\n\n"
        f"Here are your order details:\n"
        f"Order Number: {order['order_number']}\n"
        f"Product: {order['product_name']}\n"
        f"Order Status: {order['order_status']}\n"
        f"Total Amount: ₹{order['total_amount']}"
    )

    return {
        **clear_previous,
        "order_number": order_number,
        "customer_email": customer_email,
        "order_result": result,
        "answer": answer
    }


def ticket_create_node(state: SupportState):

    customer_email = state.get("customer_email")
    subject = state.get("ticket_subject")
    description = state.get("ticket_description")
    priority = state.get("ticket_priority", "medium")
    ticket_confirmed = state.get("ticket_confirmed", False)

    if not customer_email:
        return {
            "answer": (
                "I can help you create a support ticket. "
                "Please provide your registered email address."
            )
        }

    if not description:
        return {
            "answer": (
                "Please describe the problem you are facing "
                "so I can prepare your support ticket."
            )
        }

    if not subject:
        subject = "Customer Support Request"

    if not ticket_confirmed:
        return {
            "ticket_subject": subject,
            "answer": (
                "Here are your ticket details:\n\n"
                f"Subject: {subject}\n"
                f"Description: {description}\n"
                f"Priority: {priority}\n\n"
                "Would you like me to create this support ticket? "
                "Please confirm before I proceed."
            )
        }

    result = create_ticket(
        customer_email=customer_email,
        subject=subject,
        description=description,
        priority=priority
    )

    if not result["success"]:
        return {
            "answer": result["message"]
        }

    ticket = result["ticket"]

    answer = (
        "Your support ticket has been created successfully!\n\n"
        f"Ticket ID: {ticket['ticket_id']}\n"
        f"Subject: {ticket['subject']}\n"
        f"Status: {ticket['status']}\n"
        f"Priority: {ticket['priority']}\n\n"
        "You can use your Ticket ID to check its status."
    )

    return {
        "ticket_id": ticket["ticket_id"],
        "ticket_result": result,
        "ticket_subject": subject,
        "answer": answer
    }



def ticket_status_node(state: SupportState):

    question = state["question"]

    ticket_id = state.get("ticket_id")

    if not ticket_id:
        match = re.search(
             r"\bticket\s*(?:id|number|no\.?)?\s*[:#-]?\s*(\d+)\b",
            question,
            re.IGNORECASE
        )

        if match:
            ticket_id = int(match.group(1))

    if not ticket_id:
        return {
            "answer": "Please provide your support ticket ID so I can check its status."
        }

    customer_email = state.get("customer_email")
    
    if not customer_email:
        email_match = re.search(
              r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            question
        )

        if email_match:
            customer_email = email_match.group(0)

    if not customer_email:
         return {
            "ticket_id": ticket_id,
            "answer": "Please provide your registered email address for ticket verification."
        }

    result = get_ticket_status(
        ticket_id=ticket_id,
        customer_email=customer_email
    )
    
    if not result["success"]:
        return {
            "ticket_id": ticket_id,
            "customer_email": customer_email,
            "answer": result["message"]
        }

    ticket = result["ticket"]

    answer = (
        "Here are your support ticket details:\n\n"
        f"Ticket ID: {ticket['ticket_id']}\n"
        f"Subject: {ticket['subject']}\n"
        f"Status: {ticket['status']}\n"
        f"Priority: {ticket['priority']}\n"
        f"Created At: {ticket['created_at']}"
    )

    return {
        "ticket_id": ticket_id,
        "customer_email": customer_email,
        "ticket_result": result,
        "answer": answer
    }


def escalation_node(state: SupportState):

    question = state["question"]

    customer_email = state.get("customer_email")

    if not customer_email:
        email_match = re.search(
             r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            question
        )

        if email_match:
            customer_email = email_match.group(0)

    if not customer_email:
        return {
            "answer": (
                "I can help you connect with human support. "
                "Please provide your registered email address."
            )
        }

    # get details 

    reason = state.get("escalation_reason")
    description = state.get("escalation_description")
    priority = state.get("escalation_priority", "medium")

    if not description:
        return {
            "customer_email": customer_email,
            "answer": (
                "Please describe the issue you are facing "
                "so I can prepare an escalation request."
            )
        }

    if not reason:
        reason = "Customer requested human support"

    escalation_confirmed = state.get("escalation_confirmed", False)

    if not escalation_confirmed:
        return {
            "customer_email": customer_email,
            "escalation_reason": reason,
            "escalation_description": description,
            "escalation_priority": priority,
            "answer": (
                "Here are your escalation details:\n\n"
                f"Reason: {reason}\n"
                f"Description: {description}\n"
                f"Priority: {priority}\n\n"
                "Would you like me to submit this escalation "
                "request to human support? Please confirm before I proceed."
            )
        }

    result = create_escalation(
        customer_email=customer_email,
        reason=reason,
        description=description,
        priority=priority
    )

    if not result["success"]:
        return {
            "answer": result["message"]
        }

    escalation = result["escalation"]

    answer = (
        "Your escalation request has been submitted successfully!\n\n"
        f"Escalation ID: {escalation['escalation_id']}\n"
        f"Reason: {escalation['reason']}\n"
        f"Status: {escalation['status']}\n"
        f"Priority: {escalation['priority']}\n\n"
        "Your request is now pending human support review."
    )

    return {
        "customer_email": customer_email,
        "escalation_id": escalation["escalation_id"],
        "escalation_result": result,
        "escalation_reason": reason,
        "escalation_description": description,
        "escalation_priority": priority,
        "answer": answer
    }


def escalation_status_node(state: SupportState):

    question = state["question"]

    escalation_id = state.get("escalation_id")

    # Extract escalation ID from question
    if not escalation_id:
        match = re.search(
            r"\bescalation\s*(?:id|number|no\.?)?\s*[:#-]?\s*(\d+)\b",
            question,
            re.IGNORECASE
        )

        if match:
            escalation_id = int(match.group(1))

    if not escalation_id:
        return {
            "answer": "Please provide your escalation ID so I can check its status."
        }

    # Get customer email
    customer_email = state.get("customer_email")

    if not customer_email:
        email_match = re.search(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            question
        )

        if email_match:
            customer_email = email_match.group(0)

    if not customer_email:
        return {
            "escalation_id": escalation_id,
            "answer": "Please provide your registered email address for escalation verification."
        }

    # Retrieve escalation details
    result = get_escalation_status(
        escalation_id=escalation_id,
        customer_email=customer_email
    )

    if not result["success"]:
        return {
            "escalation_id": escalation_id,
            "customer_email": customer_email,
            "answer": result["message"]
        }

    escalation = result["escalation"]

    answer = (
        "Here are your escalation details:\n\n"
        f"Escalation ID: {escalation['escalation_id']}\n"
        f"Reason: {escalation['reason']}\n"
        f"Status: {escalation['status']}\n"
        f"Priority: {escalation['priority']}\n"
        f"Created At: {escalation['created_at']}"
    )

    return {
        "escalation_id": escalation_id,
        "customer_email": customer_email,
        "escalation_result": result,
        "answer": answer
    }


def route_by_intent(state: SupportState):

    return state["intent"]


builder = StateGraph(SupportState)

builder.add_node("intent", intent_node)
builder.add_node("policy", policy_node)
builder.add_node("order", order_node)

builder.add_node("ticket_create", ticket_create_node)
builder.add_node("ticket_status", ticket_status_node)

builder.add_node("escalation", escalation_node)
builder.add_node("escalation_status", escalation_status_node)


builder.add_edge(START, "intent")


builder.add_conditional_edges(
    "intent",
    route_by_intent,
    {
        "policy": "policy",
        "order": "order",
        "ticket_create": "ticket_create",
        "ticket_status": "ticket_status",
        "escalation": "escalation",
        "escalation_status": "escalation_status"
    }
)


builder.add_edge("policy", END)
builder.add_edge("order", END)
builder.add_edge("ticket_create", END)
builder.add_edge("ticket_status", END)
builder.add_edge("escalation", END)
builder.add_edge("escalation_status", END)


support_graph = builder.compile()
