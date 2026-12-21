from uuid import uuid4

import re

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.agents.graph import support_graph

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

chat_sessions = {}

class ChatRequest(BaseModel):
    question: str = Field(min_length=1)
    session_id: str | None = None

    customer_email: str | None = None
    order_number: str | None = None
    ticket_id: int | None = None

    ticket_subject: str | None = None
    ticket_description: str | None = None
    ticket_priority: str | None = None
    ticket_confirmed: bool = False
    ticket_cancelled: bool = False

    escalation_reason: str | None = None
    escalation_description: str | None = None
    escalation_priority: str | None = None
    escalation_confirmed: bool = False
    escalation_cancelled: bool = False
    escalation_id: int | None = None

class ChatResponse(BaseModel):
    session_id: str
    intent: str | None = None
    answer: str
    sources: list[dict] = Field(default_factory=list)
    order_result: dict | None = None
    ticket_result: dict | None = None
    escalation_result: dict | None = None


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        session_id = request.session_id or str(uuid4())

        previous_state = chat_sessions.get(session_id,{})
        if request.ticket_confirmed and not previous_state.get("ticket_pending"):
            raise HTTPException(
                status_code=409,
                detail="There is no pending ticket confirmation for this conversation."
            )

        request_data = request.model_dump(
            exclude={
                "session_id",
                "ticket_confirmed",
                "ticket_cancelled",
                "escalation_confirmed"
            },
            exclude_none=True
        )

        input_state = {
            **previous_state,
            **request_data
        }

        input_state["question"] = request.question

        # Detect a new order lookup
        order_match = re.search(
            r"\bTS\d+\b",
            request.question,
            re.IGNORECASE
        )

        is_order_request = bool(order_match or request.order_number)

        if is_order_request:

            # Use the order number from the current request
            if order_match:
                input_state["order_number"] = order_match.group(0).upper()

            # Clear previous order data
            input_state["order_result"] = None
            input_state["order"] = None

            # Extract email from the current question first
            email_match = re.search(
                r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
                request.question
            )

            if email_match:
                input_state["customer_email"] = email_match.group(0)
            elif request.customer_email:
                input_state["customer_email"] = request.customer_email
            else:
                input_state["customer_email"] = None

        input_state["ticket_confirmed"] = request.ticket_confirmed
        input_state["ticket_cancelled"] = request.ticket_cancelled
        input_state["escalation_confirmed"] = request.escalation_confirmed

        previous_answer = previous_state.get("answer", "")
        escalation_already_created = (
            previous_state.get("escalation_result") is not None
            and previous_state.get("escalation_pending") is False
            and "escalation request has been submitted successfully"
            in previous_answer.lower()
        )

        if request.escalation_confirmed and escalation_already_created:

            answer = (
                "Your previous escalation request has already been submitted successfully. "
                f"Escalation ID: {previous_state.get('escalation_id')}. "
                "No duplicate escalation has been created."
            )

            chat_sessions[session_id] = {
                **previous_state,
                "answer": answer
            }

            return ChatResponse(
                session_id=session_id,
                intent="escalation",
                answer=answer,
                sources=[],
                escalation_result=previous_state.get("escalation_result")
            )

        is_repeated_confirmation = bool(
            re.search(
                r"\b(yes|yeah|yep|sure|confirm|confirmed|proceed|create it|go ahead|please do)\b",
                request.question.lower()
            )
        )

        ticket_already_created = (
            previous_state.get("ticket_result") is not None
            and previous_state.get("ticket_pending") is False
            and "ticket has been created successfully" in previous_answer.lower()
        )

        if is_repeated_confirmation and ticket_already_created:

            answer = (
                "Your previous support ticket has already been created successfully. "
                f"Ticket ID: {previous_state.get('ticket_id')}. "
                "No duplicate ticket has been created."
            )

            chat_sessions[session_id] = {
                **previous_state,
                "answer": answer
            }

            return ChatResponse(
                session_id=session_id,
                intent="ticket_create",
                answer=answer,
                sources=[],
                ticket_result=previous_state.get("ticket_result")
            )
        result = support_graph.invoke(input_state)

        chat_sessions[session_id] = result


        return ChatResponse(
            session_id=session_id,
            intent=result.get("intent"),
            answer=result.get("answer", "No response generated."),
            sources=result.get("sources", []),
            order_result=result.get("order_result"),
            ticket_result=result.get("ticket_result"),
            escalation_result=result.get("escalation_result")
        )

    except HTTPException:
        raise


    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request."
        ) from exc