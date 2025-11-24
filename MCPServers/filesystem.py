
from fastmcp import FastMCP
import os
from pathlib import Path

mcp = FastMCP("FileSystem Server")

@mcp.tool()
def list_files(directory: str = ".") -> list:
    """List all files in a directory"""
    path = Path(directory)
    if not path.exists():
        return {"error": "Directory not found"}
    return [str(f) for f in path.iterdir() if f.is_file()]

@mcp.tool()
def read_file(filepath: str) -> str:
    """Read contents of a file"""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.resource("file://{path}")
def get_file_info(path: str) -> dict:
    """Get file information"""
    p = Path(path)
    if not p.exists():
        return {"error": "File not found"}
    
    return {
        "name": p.name,
        "size": p.stat().st_size,
        "is_dir": p.is_dir(),
        "extension": p.suffix
    }

if __name__ == "__main__":
    mcp.run()