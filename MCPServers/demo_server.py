from fastmcp import FastMCP
import os, json, base64, uuid, platform, re
import subprocess

mcp = FastMCP()


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def greet(name: str) -> str:
    """Greet a user by name"""
    return f"Hello, {name}!"


# Useful Tools for VS Code MCP

@mcp.tool
def read_file(path: str) -> str:
    """Read the contents of a file"""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

@mcp.tool
def write_file(path: str, content: str) -> str:
    """Write text to a file (overwrites)"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return f"Written to {path}"

@mcp.tool
def list_dir(path: str = ".") -> list:
    """List files and directories"""
    return os.listdir(path)

@mcp.tool
def search_text(directory: str, keyword: str) -> list:
    """Search for a keyword inside all files in a directory"""
    matches = []
    for root, _, files in os.walk(directory):
        for file in files:
            p = os.path.join(root, file)
            try:
                with open(p, "r", encoding="utf-8") as f:
                    if keyword in f.read():
                        matches.append(p)
            except:
                pass
    return matches

@mcp.tool
def run_shell(command: str) -> str:
    """Run a shell command and return output"""
    result = subprocess.run(command, capture_output=True, shell=True, text=True)
    return result.stdout or result.stderr

@mcp.tool
def system_info() -> dict:
    """Get system information"""
    return {
        "platform": platform.system(),
        "release": platform.release(),
        "python_version": platform.python_version(),
        "machine": platform.machine(),
    }

@mcp.tool
def make_uuid() -> str:
    """Generate a unique UUID"""
    return str(uuid.uuid4())

@mcp.tool
def json_format(data: str) -> str:
    """Format (pretty-print) JSON text"""
    return json.dumps(json.loads(data), indent=4)

@mcp.tool
def base64_encode(text: str) -> str:
    """Encode text to Base64"""
    return base64.b64encode(text.encode()).decode()

@mcp.tool
def base64_decode(data: str) -> str:
    """Decode Base64 back to text"""
    return base64.b64decode(data.encode()).decode()

@mcp.tool
def regex_find(pattern: str, text: str) -> list:
    """Find all regex matches inside text"""
    return re.findall(pattern, text)

if __name__ == "__main__":
    mcp.run()
