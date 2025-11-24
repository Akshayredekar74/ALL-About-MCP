from fastmcp import FastMCP

# Initialize server
mcp = FastMCP("My First Server")

# Add a tool (function LLMs can execute)
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

# Add a resource (read-only data)
@mcp.resource("config://settings")
def get_config() -> dict:
    """Get server configuration"""
    return {"version": "1.0", "status": "active"}

# Add a dynamic resource with parameters
@mcp.resource("greeting://{name}")
def greet(name: str) -> str:
    """Get personalized greeting"""
    return f"Hello, {name}! Welcome to MCP!"

# Run the server
if __name__ == "__main__":
    mcp.run()