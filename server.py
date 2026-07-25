# import FastMCP from the mcp.server.fastmcp module
from mcp.server.fastmcp import FastMCP

# Create a FastMCP instance with the name "Calculator Server"
mcp = FastMCP("Calculator Server")

# Define a tool for adding two numbers
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Define a tool for subtracting two numbers
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Define a tool for multiplying two numbers
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

# Define a tool for dividing two numbers
@mcp.tool()
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    return a / b


if __name__ == "__main__":
    mcp.run()