
from mcp.server import MCPServer

# Create MCP server instance
mcp = MCPServer("my-first-mcp-server")


# Tool 1: Addition
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


# Tool 2: Multiplication
@mcp.tool()
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# Start MCP server
if __name__ == "__main__":
    mcp.run()
