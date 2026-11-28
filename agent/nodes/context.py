from BuiltInTools.System.timeFunctions import getCurrentTime, getCurrentTimezone
import requests
from BuiltInTools.System.memory import addMemory, searchMemory, extractMemories
from episode import getEpisode, checkEpisodeRelevance, mergeEpisode
from state import State

def getLocation():
    try:
        response = requests.get(
            "https://ipwho.is/",
            timeout=3
        )
        response.raise_for_status()
        data = response.json()
        return {
            "city": data.get("city"),
            "state": data.get("region"),
            "country": data.get("country"),
            # "latitude": data.get("latitude"),
            # "longitude": data.get("longitude"),
            "source": "ip"
        }
    except requests.RequestException:
        return None

def getEnvironment():
    timezone = getCurrentTimezone()
    location = getLocation()
    return {
        "datetime": getCurrentTime(timezone),
        "timezone": timezone,
        "location": location
    }

def loadMemories(state: State):
    # print("Loading memories...")
    userMessage = state["messages"][0].content
    memories = searchMemory(1, userMessage)
    return {
        "memories": memories
    }

def loadEpisode(state: State):
    # print("Loading episode...")
    currentEpisode = getEpisode()
    userMessage = state["messages"][0].content
    if not currentEpisode:
        return {
            "currentEpisode": None
        }
    if checkEpisodeRelevance(currentEpisode["content"], userMessage):
        # print("Episode relevante")
        # Ask LLM if episode and message are compatible
        return {
            "currentEpisode": currentEpisode
        }
    else:
        # print("Episode irrelevante, guardar memorias")
        saveMemories(currentEpisode)
        return {
        "currentEpisode": None
    }

#Está duplicada en agentGraph.py, debería eliminarse de uno de los dos lugares
def saveMemories(currentEpisode: dict):
    newMemories = extractMemories(currentEpisode["content"])
    for memory in newMemories:
        addMemory(1, memory, currentEpisode["id"])