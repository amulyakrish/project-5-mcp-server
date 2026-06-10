# Project 5 — MCP Server (Data Analyst Tools)

A custom MCP (Model Context Protocol) server that exposes data analyst
tools to any MCP-compatible AI client — including Claude Desktop.
Claude calls your local Python functions directly from conversation.

---

## How This Is Ahead of Project 4

| Project 4 — Tool Use            | Project 5 — MCP Server                           |
| ------------------------------- | ------------------------------------------------ |
| Tools only your app could use   | Any MCP client can use your tools                |
| Gemini SDK specific             | Model agnostic — works with Claude, GPT, any LLM |
| You hardcoded which tools exist | Client discovers tools automatically             |
| No standard protocol            | Standard MCP protocol                            |
| Private function calls          | Publicly accessible tool server                  |

**Project 4:** You built a private chef that only your restaurant uses.
**Project 5:** You opened a restaurant anyone can walk into.

---

## What We Built

A stdio MCP server that exposes 5 data analyst tools.
When connected to Claude Desktop, Claude discovers and calls
these tools automatically based on your natural language questions.

```
You type in Claude Desktop:
"What is the mean and median of [23, 45, 12, 67, 34, 89]?"
         ↓
Claude discovers your MCP server tools
         ↓
Claude calls get_data_statistics() on YOUR local Python
         ↓
Your venv Python executes the function
         ↓
Result returned to Claude
         ↓
Claude synthesizes the final answer
```

---

## Available Tools

| Tool                   | Description                                     |
| ---------------------- | ----------------------------------------------- |
| `calculate_expression` | Evaluates math expressions                      |
| `get_data_statistics`  | mean, median, stdev, variance                   |
| `filter_numbers`       | Filter list by condition (gt, lt, gte, lte, eq) |
| `sort_numbers`         | Sort list asc or desc                           |
| `find_max_min_values`  | Find max/min with index positions               |

---

## Tech Stack

- Python 3.11+
- MCP (Model Context Protocol) — `mcp[cli]`
- FastMCP — high level MCP server framework
- Claude Desktop (MCP client)

---

## Project Structure

```
project-5-mcp-server/
├── server.py          ← MCP server entry point
├── tools/
│   ├── __init__.py
│   └── analyst.py     ← actual Python functions
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone and install

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

### 2. Test server starts

```bash
python server.py
# Should hang — waiting for MCP client input
# Ctrl+C to stop
# No errors = server is working
```

### 3. Connect to Claude Desktop

Find the real config file — if installed via Microsoft Store or MSIX:

```
%LOCALAPPDATA%\Packages\Claude_pzs888888888\LocalCache\Roaming\Claude\claude_desktop_config.json
```

If installed normally:

```
%APPDATA%\Claude\claude_desktop_config.json
```

Add to config:

```json
{
  "mcpServers": {
    "data-analyst": {
      "command": "C:\\full\\path\\to\\venv\\Scripts\\python.exe",
      "args": ["C:\\full\\path\\to\\project-5-mcp-server\\server.py"]
    }
  }
}
```

### 4. Restart Claude Desktop fully via Task Manager

### 5. Verify in Settings → Developer → data-analyst shows "running"

### 6. Test in Claude Desktop

```
What is the mean and median of [23, 45, 12, 67, 34, 89, 5, 56]?
```

---

## Lessons Learned During Development

### 1. `@mcp.tool()` vs Project 4's `types.FunctionDeclaration`

**Project 4** — manual schema definition:

```python
types.FunctionDeclaration(
    name="calculate",
    description="...",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "expression": types.Schema(type=types.Type.STRING)
        }
    )
)
```

**Project 5** — one decorator does everything:

```python
@mcp.tool()
def calculate_expression(expression: str) -> str:
    """Evaluates a math expression. Use for percentages, multiplication..."""
    return str(calculate(expression))
```

MCP auto-generates the schema from type hints and docstring.
Docstring = tool description Claude reads to decide when to call it.

---

### 2. `transport="stdio"` — How Claude Desktop Talks to Your Server

```python
mcp.run(transport="stdio")
```

Claude Desktop communicates via stdin/stdout — not HTTP.
The server reads JSON requests from stdin, writes responses to stdout.
This is why the server "hangs" when run directly — it's waiting for input.

```
Claude Desktop
     ↓ stdin  (JSON requests)
Your Python MCP Server
     ↑ stdout (JSON responses)
Claude Desktop
```

No ports. No HTTP. No network. Just pipes.

---

### 3. Always Use Full Python Path in Config

```json
"command": "python"  ← WRONG — Claude Desktop can't find it
"command": "C:\\full\\path\\venv\\Scripts\\python.exe"  ← CORRECT
```

Claude Desktop runs as a separate process and doesn't inherit your
terminal's PATH or activated venv. Always use the absolute path to
the venv Python that has your packages installed.

---

### 4. Windows MSIX Install — Wrong Config Location

If Claude Desktop was installed via Microsoft Store, the real config
is NOT at `%APPDATA%\Claude\` — it's at:

```
%LOCALAPPDATA%\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\
```

The `%APPDATA%\Claude\claude_desktop_config.json` file exists but
Claude Desktop doesn't read it. Editing the wrong file = MCP server
never starts, no error shown.

Find your actual path:

```bash
dir "%LOCALAPPDATA%\Packages" | findstr Claude
```

---

### 5. `mcp[cli]` vs `mcp`

```
pip install mcp        → core library only
pip install mcp[cli]   → core + CLI dev tools (mcp dev, mcp inspect)
```

Always use `mcp[cli]` during development. Same Python `[extras]`
convention as `fastapi[all]`, `uvicorn[standard]`.

---

### 6. Server "running" in Developer Settings ≠ Tools Working

Server can show "running" but still fail if:

- `mcp` package not installed → `ModuleNotFoundError`
- Wrong Python path → packages not found
- JSON syntax error in config → server never starts

Always check **View Logs** in Developer Settings for the real error.
The log shows the exact Python traceback.

---

## MCP vs Function Calling (Project 4) — Full Comparison

```
Function Calling (Project 4)        MCP Server (Project 5)
────────────────────────────        ──────────────────────
SDK-specific (Gemini only)          Protocol-agnostic
App calls tools internally          Any client calls your tools
Schema defined manually             Schema auto-generated
No discovery                        Automatic tool discovery
Private                             Shareable
```

MCP is function calling with a standard protocol on top —
so any AI model, any client, any language can use your tools.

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
