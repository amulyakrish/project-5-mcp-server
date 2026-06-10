FastMCP — high level MCP server framework:
mcp = FastMCP("Data Analyst Tools")

@mcp.tool() decorator:

@mcp.tool()
def calculate_expression(expression: str) -> str:

This is the entire MCP registration. One decorator exposes your function to any MCP client. Compare to Project 4 where you needed a full types.FunctionDeclaration schema.

MCP auto-generates the schema from:

Function name → tool name
Type hints → parameter types
Docstring → tool description

transport="stdio":
pythonmcp.run(transport="stdio")
Claude Desktop communicates with MCP servers via stdin/stdout — not HTTP. The server reads requests from stdin and writes responses to stdout.
Claude Desktop
↓ stdin
MCP Server (your Python process)
↓ stdout
Claude Desktop
This is different from FastAPI which uses HTTP. MCP stdio is simpler — no ports, no HTTP overhead.

Test The Server Runs
bashpython server.py
It will appear to hang — that's correct. It's waiting for MCP client input on stdin. Press Ctrl+C to stop.

Why It "Hangs"
MCP stdio server = waiting for input on stdin
No input coming = appears frozen
This is correct = server is running and ready

Now Connect to Claude Desktop

Run in terminal
dir "%LOCALAPPDATA%\Packages" | findstr Claude

You'll see something like:
Claude_pzsabcde

1. Open it in VS Code:
   code "%LOCALAPPDATA%\Packages\Claude_pzsabcde\LocalCache\Roaming\Claude\claude_desktop_config.json"

Step 2 — Add Your MCP Server
Add this to the config file:
json{
"mcpServers": {
"data-analyst": {
"command": "python",
"args": [
"C:\\dev\\ai-engineering-portfolio\\project-5-mcp-server\\server.py"
]
}
}
}

If the file already has content, merge it — don't replace existing servers.

Step 3 — Restart Claude Desktop
Close and reopen Claude Desktop completely.

Step 4 — Verify Tools Are Connected
In Claude Desktop look for the hammer 🔨 icon at the bottom of the chat input. Click it — you should see your 5 tools listed:
✅ calculate_expression
✅ get_data_statistics
✅ filter_numbers
✅ sort_numbers
✅ find_max_min_values

Step 5 — Test It
Type in Claude Desktop:
What is the mean and median of [23, 45, 12, 67, 34, 89, 5, 56]?
Claude should call your local Python tools and answer using the results.
