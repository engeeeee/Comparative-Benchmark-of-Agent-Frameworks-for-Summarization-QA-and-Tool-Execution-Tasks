import os
from typing import Annotated, TypedDict, Union
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode, tools_condition

# Mock Tools (Same as LangChain for consistency)
@tool
def get_weather(location: str) -> str:
    """Get the current weather for a specific location."""
    return f"The weather in {location} is sunny with a temperature of 25°C."

@tool
def search(query: str) -> str:
    """Search for information online."""
    return f"Search results for: {query}. [Result 1: ...]"

# State definition
class AgentState(TypedDict):
    messages: list[BaseMessage]

class LangGraphAgent:
    def __init__(self, model_name="gemini-1.5-flash"):
        self.tools = [get_weather, search]
        self.llm = ChatGoogleGenerativeAI(model=model_name, temperature=0).bind_tools(self.tools)
        
        # Build the graph
        builder = StateGraph(AgentState)
        
        # Define nodes
        builder.add_node("agent", self.call_model)
        builder.add_node("tools", ToolNode(self.tools))
        
        # Define edges
        builder.set_entry_point("agent")
        builder.add_conditional_edges(
            "agent",
            tools_condition,
        )
        builder.add_edge("tools", "agent")
        
        self.graph = builder.compile()

    def call_model(self, state: AgentState):
        messages = state["messages"]
        response = self.llm.invoke(messages)
        return {"messages": [response]}

    def run(self, input_text: str):
        inputs = {"messages": [HumanMessage(content=input_text)]}
        result = self.graph.invoke(inputs)
        return result["messages"][-1].content

if __name__ == "__main__":
    if not os.environ.get("GOOGLE_API_KEY"):
        print("Please set GOOGLE_API_KEY environment variable.")
    else:
        agent = LangGraphAgent()
        print(agent.run("What is the weather in Tokyo?"))
