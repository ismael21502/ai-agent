from BuiltInTools.tvController import tvController
from BuiltInTools.modelSelector import delegateToAI
from BuiltInTools.Files.fileManager import listFiles, readFile, findFiles, overwriteFile, createDirectory, moveFile
from BuiltInTools.Google.gmail import getEmails, deleteEmail, readEmail
from BuiltInTools.System.weather import getCurrentWeather, getWeatherBetween, getWeatherAt
from BuiltInTools.System.timeFunctions import getCurrentTime, getCurrentTimeTool, getCurrentTimezone, addTime, substractTime, timeDiff
from langchain_community.tools import DuckDuckGoSearchRun
from langgraph.prebuilt import ToolNode

search = DuckDuckGoSearchRun()

tools = [tvController,
            search,
            delegateToAI,
            listFiles, readFile, findFiles, overwriteFile, createDirectory, moveFile,
            getCurrentTimeTool, addTime, substractTime, timeDiff,
            getEmails, deleteEmail, readEmail,
            getCurrentWeather, getWeatherAt, getWeatherBetween]

toolNode = ToolNode(tools)