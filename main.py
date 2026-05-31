from fastmcp import FastMCP
import random
import json

#create the FastMcp insttance 
mcp = FastMCP(name="Test MCP Server")

@mcp.tool()
def add(a: int, b: int):
    """Add two numbers"""
    return a + b


@mcp.tool()
def get_random_number() -> int:
    return random.randint(1, 100)


if __name__ == "__main__":
    # Run on HTTP transport remotely so other clients can connect!
    # host="0.0.0.0" binds to all network interfaces.
    mcp.run(transport="http", host="0.0.0.0", port=8080)
