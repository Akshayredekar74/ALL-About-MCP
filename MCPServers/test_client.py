
from fastmcp import FastMCP, Client
import asyncio

mcp = FastMCP("My Server")

@mcp.tool()
def multiply(x: int, y: int) -> int:
    """Multiply two numbers"""
    return x * y

async def main():
    async with Client(mcp) as client:
        # List available tools
        tools = await client.list_tools()
        print("Tools:", tools)
        
        # Call a tool
        result = await client.call_tool("multiply", {"x": 5, "y": 3})
        print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())