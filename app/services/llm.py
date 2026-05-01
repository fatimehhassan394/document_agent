from langchain_ollama import ChatOllama

def get_llm():
    return ChatOllama(
        model="llama3",   # or "phi3"
        temperature=0
    )