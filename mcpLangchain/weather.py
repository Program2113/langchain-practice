from mcp.server import FastMCP
from tool_result import ToolResult


mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """Get the weather location"""
    return ToolResult(
        ok= True, 
        result = f"The weather at {location} is sunny."
    )

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
