from typing import TypedDict, NotRequired


class SupportSource(TypedDict):
    filename :str | None
    page: int | None

class SupportState(TypedDict):

    question : str 
    session_id: NotRequired[str]

    customer_email: NotRequired[str]

    intent : NotRequired[str]

    order_number: NotRequired[str]
    order_result: NotRequired[dict[str, object]]

    ticket_id: NotRequired[int]
    ticket_subject: NotRequired[str]
    ticket_description: NotRequired[str]
    ticket_priority: NotRequired[str]
    ticket_result: NotRequired[dict[str, object]]
    ticket_confirmed: NotRequired[bool]
    ticket_pending: NotRequired[bool]
    ticket_cancelled: NotRequired[bool]

    escalation_reason: NotRequired[str]
    escalation_description: NotRequired[str]
    escalation_priority: NotRequired[str]
    escalation_id: NotRequired[int]
    escalation_result: NotRequired[dict[str, object]]
    escalation_confirmed: NotRequired[bool]
    escalation_pending: NotRequired[bool]
    escalation_cancelled: NotRequired[bool]

    context : NotRequired[str]
    sources: NotRequired[list[SupportSource]]

    answer: NotRequired[str] 