import os
from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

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


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    allowed_host = os.environ.get(
        "MCP_ALLOWED_HOST", "localhost"
    )

    security = TransportSecuritySettings(
        allowed_hosts=[
            allowed_host,
            f"{allowed_host}:*"
        ]
    )

    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        transport_security=security
    )
