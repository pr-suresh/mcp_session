from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from simple_tools import SimpleTools

load_dotenv()

mcp = FastMCP("simple-mcp-server")
tools = SimpleTools()

@mcp.tool()
def reverse_text(text: str) -> str:
    """Reverse any text string"""
    return tools.reverse_text(text)

@mcp.tool()
def count_words(text: str) -> str:
    """Count words, characters, and lines in text"""
    result = tools.count_words(text)
    return f"Words: {result['words']}\nCharacters: {result['characters']}\nCharacters (no spaces): {result['characters_no_spaces']}\nLines: {result['lines']}"

@mcp.tool()
def calculate(expression: str) -> str:
    """Evaluate a mathematical expression. Supports +, -, *, /, **, and parentheses"""
    return tools.calculate(expression)

@mcp.tool()
def get_joke() -> str:
    """Get a random programming joke"""
    return tools.get_random_joke()

@mcp.tool()
def transform_text(text: str, operation: str = "upper") -> str:
    """Transform text with operations: upper, lower, title, capitalize, or swapcase"""
    return tools.text_transform(text, operation)

@mcp.tool()
def generate_password(length: int = 12, include_symbols: bool = True) -> str:
    """Generate a secure random password"""
    return tools.generate_password(length, include_symbols)

if __name__ == "__main__":
    mcp.run(transport="stdio")