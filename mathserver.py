from mcp.server.fastmcp import FastMCP
mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """_summary_
    Add two numbers
    """
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """
    Multiply two numbers
    """
    return a * b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """
    Divide two numbers
    """
    return a / b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """
    Subtract two numbers
    """
    return a - b

# the transport="stdio" argument tells the server to:
# The standard input (stdin) and output (stdout) are used to communicate with the MCP server.
if __name__ == "__main__":
    mcp.run(transport="stdio")