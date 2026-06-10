# server.py
from mcp.server.fastmcp import FastMCP
from tools.analyst import (
    calculate,
    get_statistics,
    filter_data,
    sort_data,
    find_max_min,
)

# Create MCP server instance
# Name appears in Claude Desktop's tool list
mcp = FastMCP("Data Analyst Tools")


# -------------------------------------------
# CONCEPT: MCP TOOL REGISTRATION
# @mcp.tool() decorator exposes your Python
# function as an MCP tool that any client
# can discover and call.
#
# The docstring becomes the tool description
# that Claude reads to decide when to use it.
# Same concept as tool_definitions.py in Project 4
# but now standardized via MCP protocol.
# -------------------------------------------

@mcp.tool()
def calculate_expression(expression: str) -> str:
    """
    Evaluates a mathematical expression and returns the result.
    Use for any arithmetic: percentages, multiplication, division.
    Example: '15/100 * 2500' returns 375.0
    """
    result = calculate(expression)
    return str(result)


@mcp.tool()
def get_data_statistics(data: list[float], metric: str) -> str:
    """
    Calculates statistical metrics for a list of numbers.
    metric must be one of: mean, median, stdev, variance
    Example: data=[23,45,12], metric='mean' returns 26.67
    """
    result = get_statistics(data, metric)
    return str(result)


@mcp.tool()
def filter_numbers(data: list[float], operator: str, value: float) -> str:
    """
    Filters a list of numbers by a condition.
    operator must be one of: gt, lt, gte, lte, eq
    Example: data=[1,5,3,8], operator='gt', value=3 returns [5,8]
    """
    result = filter_data(data, operator, value)
    return str(result)


@mcp.tool()
def sort_numbers(data: list[float], order: str = "asc") -> str:
    """
    Sorts a list of numbers.
    order must be 'asc' for ascending or 'desc' for descending.
    """
    result = sort_data(data, order)
    return str(result)


@mcp.tool()
def find_max_min_values(data: list[float]) -> str:
    """
    Finds the maximum and minimum values in a list
    along with their index positions.
    """
    result = find_max_min(data)
    return str(result)


if __name__ == "__main__":
    # Run as stdio MCP server
    # Claude Desktop communicates via stdin/stdout
    mcp.run(transport="stdio")