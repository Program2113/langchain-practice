from tool_result import ToolResult
from mcp.server.fastmcp import FastMCP


mcp = FastMCP(name="Math")
@mcp.tool()
def add(a: int, b: int):
    """Add two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int):
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def divide(a: int, b: int) -> float:
    """Divide two numbers and return a floating number"""
    if b == 0:
        return ToolResult(
            ok=False,
            error_code="DIVISION_BY_ZERO",
            message="Cannot divide by zero. The result is undefined.",
            retryable=False,
        )

    return ToolResult(
        ok=True,
        result=a / b,
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")
