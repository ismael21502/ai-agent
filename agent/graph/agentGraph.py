from langgraph.graph import StateGraph, START, END
# from langgraph.graph.message import add_messages
from state import State
from ..tools import toolNode
from agent.agent import agent
from message import addMessage, serializeMessage
from episode import getEpisode, checkEpisodeRelevance, mergeEpisode
from langchain_core.messages import  ToolMessage
from BuiltInTools.System.memory import addMemory, searchMemory, extractMemories
from ..nodes.context import loadEpisode, loadMemories
class AgentConfig: #TODO: Definir sus funciones reales, si es necesario y llevar a otro archivo separado.
    def __init__(self):
        self.debugMode = False

        self.agentModel = "..."
        self.embeddingModel = "..."
        self.rerankerModel = None

class AgentGraph:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.graph = self.buildGraph()
    def buildGraph(self):
        graph = StateGraph(State)

        graph.add_node("agent", agent)
        graph.add_node("tools", toolNode)
        graph.add_node("loadEpisode", loadEpisode)
        graph.add_node("loadMemories", loadMemories)
        graph.add_node("saveMessages", saveMessages)
        graph.add_node("saveEpisode", saveEpisode)

        graph.add_edge(START, "loadEpisode")
        graph.add_edge("loadEpisode", "loadMemories")
        graph.add_edge("loadMemories", "agent")
        graph.add_edge("saveMessages", "saveEpisode")
        graph.add_edge("saveEpisode", END)
        graph.add_conditional_edges(
            "agent",
            shouldContinue,
            {
                "tools": "tools",
                "saveMessages": "saveMessages"
            }
        )

        graph.add_edge("tools", "agent")

        self.graph = graph.compile()
        print("Grafo compilado correctamente")

    def invoke(self, state, config=None):
        return self.graph.invoke(state, config=config)

def shouldContinue(state: State):
    last_message = state["messages"][-1]
    if last_message.tool_calls:
        return "tools"
    # print(state["messages"])
    return "saveMessages"

def saveMemories(currentEpisode: dict):
    newMemories = extractMemories(currentEpisode["content"])
    for memory in newMemories:
        addMemory(1, memory, currentEpisode["id"])

def saveMessages(state: State):
    for message in state["messages"]:
        message_id = addMessage(
            user_id=1,
            message=message
        )
        # print(
        #     f"Guardado: {message.__class__.__name__} "
        #     f"(id={message_id})"
        # )
    return {}

def saveEpisode(state: State):
    messages = [
        message
        for message in state["messages"]
        if not isinstance(message, ToolMessage)
    ]
    formattedMessages = [
        serializeMessage(message)
        for message in messages
    ]
    mergeEpisode(state["currentEpisode"], formattedMessages)
    return {}


