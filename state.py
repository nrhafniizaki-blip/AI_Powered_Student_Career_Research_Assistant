from typing import TypedDict
from typing_extensions import Annotated
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    user_request: str
    response: str
    messages: Annotated[list, add_messages]
    last_agent: str