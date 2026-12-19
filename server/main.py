
from mcp.server.fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("GuardMCP")


@mcp.tool()
def greet(name: str) -> str:
    """Greet a user by name."""
    return f"Hello {name}! Welcome to GuardMCP."


if __name__ == "__main__":
    mcp.run(transport="stdio")

