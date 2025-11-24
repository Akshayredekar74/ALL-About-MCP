# server_diagnostics.py
from fastmcp import FastMCP
import platform
import psutil
import shutil
import subprocess
import time
import os
import socket
from fastmcp import FastMCP
import os, json, base64, uuid, platform, re
import subprocess


mcp = FastMCP()

# --- Basic / existing utilities (keep or merge with your server) ---
@mcp.tool
def system_info() -> dict:
    return {
        "platform": platform.system(),
        "release": platform.release(),
        "python_version": platform.python_version(),
        "machine": platform.machine(),
    }

# --- Diagnostics tools ---

@mcp.tool
def cpu_usage(interval: float = 0.5, percpu: bool = False) -> dict:
    """
    Return cpu usage percent. `interval` seconds measured.
    """
    # psutil.cpu_percent blocks for interval to measure; return timestamp + value
    percent = psutil.cpu_percent(interval=interval, percpu=percpu)
    return {"timestamp": time.time(), "percent": percent}

@mcp.tool
def memory_usage() -> dict:
    """
    Return memory usage summary (virtual and swap).
    """
    vm = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        "virtual_total": vm.total,
        "virtual_available": vm.available,
        "virtual_used": vm.used,
        "virtual_percent": vm.percent,
        "swap_total": swap.total,
        "swap_used": swap.used,
        "swap_percent": swap.percent,
    }

@mcp.tool
def disk_summary(path: str = "/") -> dict:
    """
    Summary for disk usage of the provided path and partitions.
    """
    usage = psutil.disk_usage(path)
    partitions = []
    for p in psutil.disk_partitions(all=False):
        try:
            u = psutil.disk_usage(p.mountpoint)
            partitions.append({
                "device": p.device,
                "mountpoint": p.mountpoint,
                "fstype": p.fstype,
                "total": u.total,
                "used": u.used,
                "free": u.free,
                "percent": u.percent
            })
        except PermissionError:
            partitions.append({
                "device": p.device,
                "mountpoint": p.mountpoint,
                "fstype": p.fstype,
                "error": "permission denied"
            })
    # Also include human-friendly totals for the requested path
    return {
        "path": path,
        "total": usage.total,
        "used": usage.used,
        "free": usage.free,
        "percent": usage.percent,
        "partitions": partitions
    }

@mcp.tool
def list_processes(limit: int = 50, sort_by: str = "cpu") -> list:
    """
    Return list of processes as dicts. `sort_by` can be 'cpu' or 'memory'.
    """
    procs = []
    for p in psutil.process_iter(attrs=["pid", "name", "username", "cpu_percent", "memory_info"]):
        info = p.info
        mem = info.get("memory_info")
        procs.append({
            "pid": info.get("pid"),
            "name": info.get("name"),
            "user": info.get("username"),
            "cpu_percent": info.get("cpu_percent"),
            "memory_rss": getattr(mem, "rss", None)
        })
    if sort_by == "cpu":
        procs.sort(key=lambda x: (x.get("cpu_percent") or 0), reverse=True)
    elif sort_by == "memory":
        procs.sort(key=lambda x: (x.get("memory_rss") or 0), reverse=True)
    return procs[:limit]

@mcp.tool
def kill_process(pid: int, force: bool = False) -> dict:
    """
    Try to terminate a process (safe use only). If force=True, will try kill/terminate aggressively.
    """
    try:
        p = psutil.Process(pid)
        p.terminate()
        try:
            p.wait(timeout=3)
            return {"pid": pid, "status": "terminated"}
        except psutil.TimeoutExpired:
            if force:
                p.kill()
                p.wait(timeout=3)
                return {"pid": pid, "status": "killed"}
            else:
                return {"pid": pid, "status": "terminate_timeout, not killed (use force=True to kill)"}
    except psutil.NoSuchProcess:
        return {"pid": pid, "status": "no_such_process"}
    except psutil.AccessDenied:
        return {"pid": pid, "status": "access_denied"}
    except Exception as e:
        return {"pid": pid, "status": "error", "error": str(e)}

@mcp.tool
def ping(host: str, count: int = 1, timeout: int = 2) -> dict:
    """
    Ping a host (one packet by default). Returns success flag and round-trip-time in ms (if available).
    Cross-platform (uses system ping command).
    """
    system = platform.system().lower()
    if system == "windows":
        cmd = ["ping", "-n", str(count), "-w", str(timeout * 1000), host]
    else:
        # On unix-like, -c count, -W timeout (seconds) for some implementations
        cmd = ["ping", "-c", str(count), "-W", str(timeout), host]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 3)
        out = proc.stdout
        ok = proc.returncode == 0
        rtt = None
        # crude parse for rtt in ms
        for line in out.splitlines():
            if "time=" in line:
                # sample: "64 bytes from 8.8.8.8: icmp_seq=1 ttl=117 time=14.2 ms"
                try:
                    part = [p for p in line.split() if "time=" in p][0]
                    rtt = part.split("time=")[1]
                except Exception:
                    rtt = None
        return {"host": host, "success": ok, "rtt": rtt, "raw": out}
    except subprocess.TimeoutExpired:
        return {"host": host, "success": False, "error": "timeout"}
    except Exception as e:
        return {"host": host, "success": False, "error": str(e)}

# Optional: helper to expose a safe quick-check tool
@mcp.tool
def quick_health() -> dict:
    """
    Quick health summary combining cpu, memory and disk.
    """
    return {
        "cpu": cpu_usage(interval=0.1),
        "memory": memory_usage(),
        "disk": disk_summary("/")
    }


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
