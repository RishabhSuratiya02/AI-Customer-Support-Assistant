from typing import TypedDict, NotRequired


class SupportSouce(TypedDict):
    filename :str | None
    page: int | None

class SupportState(TypedDict):

    question : str 
    session_id: NotRequired[str]

    intent : NotRequired[str]

    context : NotRequired[str]
    sources: NotRequired[str]

    answer: NotRequired[str] 