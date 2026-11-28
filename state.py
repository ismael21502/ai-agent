# State
from typing import TypedDict, Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    memories: list[str]
    currentEpisode: dict
    # Timing information for each node
    node_timings: dict