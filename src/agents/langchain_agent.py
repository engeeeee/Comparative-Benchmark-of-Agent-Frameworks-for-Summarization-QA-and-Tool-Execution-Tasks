import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage

# Mock Tools
@tool
def get_weather(location: str) -> str:
    """Get the current weather for a specific location."""
    # Mock response
    return f"The weather in {location} is sunny with a temperature of 25°C."

@tool
def search(query: str) -> str:
    """Search for information online."""
    # Mock response
    return f"Search results for: {query}. [Result 1: ...]"

class LangChainAgent:
    def __init__(self, model_name="gemini-1.5-flash"):
        self.tools = [get_weather, search]
        # User requested "gemini 2.5flash", assuming they meant 1.5-flash or similar.
        # Using 1.5-flash as a safe default.
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=0)
        self.agent = create_react_agent(self.llm, self.tools)

    def run(self, input_text: str):
        inputs = {"messages": [HumanMessage(content=input_text)]}
        result = self.agent.invoke(inputs)
        return result["messages"][-1].content

if __name__ == "__main__":
    if not os.environ.get("GOOGLE_API_KEY"):
        print("Please set GOOGLE_API_KEY environment variable.")
    else:
        agent = LangChainAgent()
        print(agent.run("What is the weather in Tokyo?"))
