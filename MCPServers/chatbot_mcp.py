from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.tools import DuckDuckGoSearchResults
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
import asyncio
from IPython.display import Image, display
from langchain_mcp_adapters.client import MultiServerMCPClient
import os

load_dotenv()

FASTMCP_API_KEY = os.getenv("FASTMCP_API_KEY")
if not FASTMCP_API_KEY:
    raise RuntimeError("FASTMCP_API_KEY not found in .env")

llm = ChatOpenAI(model="gpt-5") 

client = MultiServerMCPClient({
    "arith": {
        "transport": "stdio",
        "command": "C:\\Users\\AkshayRedekar\\Documents\\lens\\MCPServers\\.venv\\Scripts\\python.exe",
        "args": ["C:\\Users\\AkshayRedekar\\Documents\\lens\\MCPServers\\demo_server.py"]
    },

    "expense": {
        "transport": "streamable_http",
        "url": "https://Expense-Tracker-MCP-Server.fastmcp.app/mcp",
        "headers": {
            "Authorization": f"Bearer {FASTMCP_API_KEY}"
        }
    }
})


class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


async def build_graph():
    tools = await client.get_tools()
    print(tools)

    llm_with_tool = llm.bind_tools(tools)

    async def chat_node(state: ChatState):
        messages = state['messages']
        response = await llm_with_tool.ainvoke(messages)
        return {"messages": [response]}

    tool_node = ToolNode(tools)

    graph = StateGraph(ChatState)

    # Add nodes
    graph.add_node('chat_node', chat_node)
    graph.add_node('tools', tool_node) 
    # Connect the edges
    graph.add_edge(START, "chat_node")
    graph.add_conditional_edges("chat_node", tools_condition)
    graph.add_edge("tools", "chat_node")

    chatbot = graph.compile()
    
    return chatbot


async def main():
    """Main async function to run the chatbot"""
    chatbot = await build_graph()
    result = await chatbot.ainvoke({
        "messages": [
            # HumanMessage(content="Find the modulo of 132354 and 23 and give the answer like a cricket commentator.")
            HumanMessage(content="Add an expense of RS 89 on vizuara youtube chnnel membership on today.")
        ]
    })
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())