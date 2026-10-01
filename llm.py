from langchain_ollama import ChatOllama, OllamaEmbeddings

embeddingModel = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

def getEmbedding(text: str):
    return embeddingModel.embed_query(text)

memoryExtractionModel = ChatOllama(
    model="qwen3.5:2b",
    temperature=0,
    reasoning=False
)

episodeRelevanceModel = ChatOllama(
    model="Gemma4:e2b",
    temperature=0,
    num_predict=2048,
    num_ctx=16384,
    reasoning=False
) 

episodeModel = ChatOllama(
    model="Gemma4:e2b",
    temperature=0,
    reasoning=False
)

agentModel = ChatOllama(
    model="qwen3.5:9b",
    temperature=0,
    num_predict=-1,
    num_ctx=65536
)

# Openrouter

# import os

# from langchain_openai import ChatOpenAI
# from langchain_ollama import OllamaEmbeddings


# memoryExtractionModel = ChatOpenAI(
#     model="nvidia/nemotron-3-ultra-550b-a55b:free",
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0
# )


# episodeRelevanceModel = ChatOpenAI(
#     model="nvidia/nemotron-3-ultra-550b-a55b:free",
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0
# )


# episodeModel = ChatOpenAI(
#     model="nvidia/nemotron-3-ultra-550b-a55b:free",
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0
# )

# agentModel = ChatOpenAI(
#     model="nvidia/nemotron-3-ultra-550b-a55b:free",
#     base_url="https://openrouter.ai/api/v1",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     temperature=0
# )