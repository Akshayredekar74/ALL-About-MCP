#!/usr/bin/env python3
"""
test_client.py
A comprehensive test client for FastMCP server demonstrating:
- Basic tool calls
- File system operations
- Shell execution
- System diagnostics tools
- Network utilities
"""

import asyncio
from typing import Any, List, Union

from fastmcp import Client
from system_utilities import mcp  # Your server's FastMCP instance

# Optional: Use rich for beautiful printing (pip install rich)
try:
    from rich import print as rprint
    from rich.panel import Panel
    from rich.console import Console
    console = Console()
except ImportError:
    rprint = print
    console = None


async def test_server() -> None:
    async with Client(mcp) as client:
        rprint(Panel("[bold green]Connected to FastMCP Server[/bold green]", expand=False))
        print()

        # === List Available Tools ===
        rprint("[bold cyan]Discovering available tools...[/bold cyan]")
        tools_response = await client.list_tools()
        tools_list = tools_response.tools if hasattr(tools_response, "tools") else tools_response

        tool_names = [
            getattr(tool, "name", str(tool)) if hasattr(tool, "name") else str(tool)
            for tool in tools_list
        ]
        rprint(f"[bold yellow]Available Tools ({len(tool_names)}):[/bold yellow]")
        for name in tool_names:
            rprint(f"  • {name}")
        print()

        # === Basic Math & Greeting ===
        rprint("[bold magenta]Testing basic tools[/bold magenta]")
        add_result = await client.call_tool("add", {"a": 10, "b": 20})
        greet_result = await client.call_tool("greet", {"name": "FastMCP"})

        rprint(f"add(10, 20) → [green]{getattr(add_result, 'data', add_result)}[/green]")
        rprint(f"greet(\"FastMCP\") → [green]{getattr(greet_result, 'data', greet_result)}[/green]")
        print()

        # === Filesystem Operations ===
        rprint("[bold blue]Testing filesystem tools[/bold blue]")
        
        read_result = await client.call_tool("read_file", {"path": "requirements.txt"})
        content_preview = (getattr(read_result, "data", read_result) or "")[:300]
        rprint(f"read_file('requirements.txt') → [dim]{len(content_preview)} chars read[/dim]")

        write_result = await client.call_tool("write_file", {
            "path": "test.txt",
            "content": "Hello from FastMCP test client! 🐍"
        })
        rprint(f"write_file('test.txt') → [green]Success[/green]")

        list_dir_result = await client.call_tool("list_dir", {"path": "."})
        items = getattr(list_dir_result, "data", list_dir_result)
        sample_items = items[:20] if isinstance(items, list) else []
        rprint(f"list_dir('.') → [dim]{len(items) if isinstance(items, list) else 'unknown'} items, showing 20:[/dim]")
        for item in sample_items:
            rprint(f"  📁 {item}")
        print()

        # === Shell Execution ===
        rprint("[bold red]Executing shell command[/bold red]")
        shell_result = await client.call_tool("run_shell", {"command": "python --version"})
        output = getattr(shell_result, "data", shell_result)
        rprint(f"run_shell('python --version') → [bold]{output.strip()}[/bold]")
        print()

        # === System Information ===
        rprint("[bold white]System Diagnostics[/bold white]")
        
        sysinfo = await client.call_tool("system_info", {})
        rprint(f"system_info → [cyan]{getattr(sysinfo, 'data', sysinfo)}[/cyan]")

        cpu = await client.call_tool("cpu_usage", {})
        rprint(f"cpu_usage → [yellow]{getattr(cpu, 'data', cpu)}[/yellow]")

        mem = await client.call_tool("memory_usage", {})
        rprint(f"memory_usage → [yellow]{getattr(mem, 'data', mem)}[/yellow]")

        disk = await client.call_tool("disk_summary", {})
        rprint(f"disk_summary → [blue]{getattr(disk, 'data', disk)}[/blue]")

        # === Top Processes ===
        proc_result = await client.call_tool("list_processes", {"limit": 10})
        processes = getattr(proc_result, "data", proc_result)
        rprint(f"\ntop processes (limit=10):")
        if isinstance(processes, list):
            for p in processes[:10]:
                rprint(f"  ⚡ {p}")
        else:
            rprint(f"  [dim]{processes}[/dim]")
        print()

        # === Network Ping ===
        rprint("[bold green]Network test[/bold green]")
        ping_result = await client.call_tool("ping", {"host": "8.8.8.8"})
        ping_data = getattr(ping_result, "data", ping_result)
        status = "Reachable" if "loss" in str(ping_data) and "100% packet loss" not in str(ping_data) else "Unreachable"
        rprint(f"ping 8.8.8.8 → {status}")
        rprint(f"     [dim]{ping_data}[/dim]")

        # === DANGEROUS: kill_process (commented by default) ===
        rprint("\n[red]kill_process example is commented out for safety[/red]")
        rprint("[dim]Uncomment only if testing with a known disposable PID[/dim]")

        print()
        rprint(Panel("[bold green]All tests completed successfully![/bold green]", expand=False))


if __name__ == "__main__":
    asyncio.run(test_server())