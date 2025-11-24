# test_client.py
import asyncio
from fastmcp import Client
from demo_server import mcp

async def test_server():
    async with Client(mcp) as client:
        print("✅ Connected\n")

        # List all tools
        tools = await client.list_tools()
        print(f"Available tools: {[t.name for t in tools]}\n")

        print("=== TOOL CALLS START ===\n")

        # 1. add
        r = await client.call_tool("add", {"a": 10, "b": 5})
        print("add:", r.data)

        # 2. greet
        r = await client.call_tool("greet", {"name": "FastMCP"})
        print("greet:", r.data)

        # 3. read_file
        # Make sure the file exists before calling
        r = await client.call_tool("read_file", {"path": "requirements.txt"})
        print("read_file:", r.data[:100], "...")

        # 4. write_file
        r = await client.call_tool(
            "write_file", 
            {"path": "sample.txt", "content": "Hello from FastMCP!"}
        )
        print("write_file:", r.data)

        # 5. list_dir
        r = await client.call_tool("list_dir", {"path": "."})
        print("list_dir:", r.data)

        # 6. search_text
        r = await client.call_tool(
            "search_text", 
            {"directory": ".", "keyword": "FastMCP"}
        )
        print("search_text:", r.data)

        # 7. run_shell
        r = await client.call_tool("run_shell", {"command": "echo Hello World"})
        print("run_shell:", r.data.strip())

        # 8. system_info
        r = await client.call_tool("system_info", {})
        print("system_info:", r.data)

        # 9. make_uuid
        r = await client.call_tool("make_uuid", {})
        print("make_uuid:", r.data)

        # 10. json_format
        r = await client.call_tool("json_format", {"data": '{"name":"akshay","age":25}'})
        print("json_format:", r.data)

        # 11. base64_encode
        r = await client.call_tool("base64_encode", {"text": "FastMCP Rocks"})
        print("base64_encode:", r.data)

        # 12. base64_decode
        r = await client.call_tool("base64_decode", {"data": r.data})
        print("base64_decode:", r.data)

        # 13. regex_find
        r = await client.call_tool(
            "regex_find", 
            {"pattern": r"\b\w{4}\b", "text": "This line has some four word items like test code demo"}
        )
        print("regex_find:", r.data)

        print("\n=== TOOL CALLS END ===")


if __name__ == "__main__":
    asyncio.run(test_server())
