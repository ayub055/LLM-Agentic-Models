from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.tools import tool


llm = ChatOllama(model="llama3.2")

# Define tools
@tool
def search(query: str) -> str:
    """Search for information on a topic."""
    return f"Search results for: {query}"

@tool
def calculator(expression: str) -> str:
    """Calculate a math expression."""
    try:
        return str(eval(expression))
    except:
        return "Invalid expression"


agent = create_agent(model=llm,tools=[search, calculator],
                    system_prompt="You are a helpful assistant.")


result = agent.invoke({
    "messages": [{"role": "user", "content": "What is 15 * 8?"}]
})

print(result["messages"][-1].content)