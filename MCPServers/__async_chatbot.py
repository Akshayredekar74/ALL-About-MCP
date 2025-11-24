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


load_dotenv()

llm = ChatOpenAI(model="gpt-5")

@tool
def calculator(first_num:float, second_num:float, operation:str):
    """Perform basic aritmatic operation on two numbers
       Supported operations add, sub, mul, div
    """

    try:
        if operation == "add":
            result = first_num + second_num
        elif operation == "sub":
            result = first_num - second_num
        elif operation == "mul":
            result = first_num*second_num
        elif operation == "div":
            if second_num == 0:
                return {"error": "divison by 0 not allowed"}
            result = first_num/second_num
        else:
            return {"error": f"unsuported operation {operation}"}
    except Exception as e:
        print(str(e))


tools = [calculator]

llm_with_tool = llm.bind_tools(tools)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def build_graph():

    async def chat_node(state: ChatState):
        messages = state['messages']
        response = await llm_with_tool.ainvoke(messages)
        return {"messages": [response]}

    tool_node = ToolNode(tools)

    graph = StateGraph(ChatState)

    #add nodes
    graph.add_node('chat_node', chat_node)
    graph.add_node('tool_node', tool_node)

    # connect the edges
    graph.add_edge("START", chat_node),
    graph.add_conditional_edges(tool_node, tools_condition)
    graph.add_edge("tools", "chat_node")

    chatbot = graph.compile()
    png_path = graph.get_graph().draw_mermaid_png()
    open("graph.png", "wb").write(open(png_path, "rb").read())

    return chatbot


async def main():
    chatbot=build_graph()
    result = await chatbot.ainvoke({"messages":[HumanMessage(content="Find the modulo of 132354 and 23 and gvie gvie answer like cricket commentator.")]})

    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main)

