from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp =  FastMCP(name="calc-mcp", description="A simple calculator MCP server")

@mcp.tool()
def add(a:int|float, b:int|float) -> int|float:
    """addition of numbers

    Args:
        a (int | float): number
        b (int | float): number

    Returns:
        int|float: number
    """
    return a+b

@mcp.tool()
def subtraction(a:int|float, b:int|float) -> int|float:
    """Subtracting two numbers
    Args:
        a (int | float): number
        b (int | float): number

    Returns:
        int|float: number
    """
    return a-b

@mcp.tool()
def division(a:int|float, b:int|float) -> int|float:
    """Division of numbers

    Args:
        a (int | float): number
        b (int | float): number

    Returns:
        int|float: number
    """
    return a/b

@mcp.tool()
def multiplication(a:int|float, b:int|float) -> int|float:
    """Multiply the number

    Args:
        a (int | float): number
        b (int | float): number

    Returns:
        int|float: number
    """
    return a*b

if __name__ == "__main__":
    mcp.run(transport="stdio")