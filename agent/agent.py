from state import State
from langchain_core.messages import SystemMessage
from llm import agentModel
from agent.tools import tools
from agent.nodes.context import getEnvironment

#Esto va en tools.py? 
agentModel = agentModel.bind_tools(tools)

def agent(state: State):
    environment = getEnvironment()
    if environment["location"]:
        locationText = f"""\\
        - City: {environment["location"]["city"]}
        - State: {environment["location"]["state"]}
        - Country: {environment["location"]["country"]}"""
    else:
        locationText = "No data available."
    environmentText = f"""\\
        Current user environment:
        - Date and time: {environment["datetime"]}
        - Timezone: {environment["timezone"]}
        - Location:
        {locationText}"""
    messages = [
        SystemMessage(content=environmentText),
    ]
    if state["memories"]:
        memoryText = "\n".join(
            f"- {memory}"
            for memory in state["memories"]
        )
        messages.append(
            SystemMessage(
                content=f"Relevant facts about the user:\\n{memoryText}"
            )
        )
    if state["currentEpisode"]:
        messages.append(
                    SystemMessage(
                        content=f"Summary of the last conversation: :\\n{state["currentEpisode"]["content"]}"
                    )
                )
    messages.extend(state["messages"])
    response = agentModel.invoke(messages)
    return {
        "messages": [response]
    }