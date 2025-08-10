# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Running the MCP Server
```bash
uv run server.py
```

### Testing the Simple Tools
```bash
uv run test_simple_tools.py
```

### Installing Dependencies
```bash
uv sync
```

## Architecture Overview

This is an MCP (Model Context Protocol) server implementation that provides simple, beginner-friendly tools accessible via the MCP protocol. The architecture consists of:

1. **MCP Server** (`server.py`): FastMCP-based server that exposes tools via stdio transport
   - `reverse_text`: Reverses any text string
   - `count_words`: Counts words, characters, and lines in text
   - `calculate`: Safely evaluates mathematical expressions
   - `get_joke`: Returns a random programming joke
   - `transform_text`: Transforms text (upper, lower, title, capitalize, swapcase)
   - `generate_password`: Generates secure random passwords

2. **Tool Implementations**:
   - `SimpleTools` class (`simple_tools.py`): Collection of utility functions that don't require external APIs
   - No external dependencies needed - works out of the box!

3. **Testing**: 
   - `test_simple_tools.py`: Comprehensive test script for all simple tools
   - Validates all tool functionality with various test cases

## Key Configuration

### Environment Setup
No API keys required! The simple tools work out of the box without any configuration.

### MCP Configuration for Cursor
Add to MCP Settings in Cursor (~/.cursor/mcp.json):
```json
{
    "mcpServers": {
        "simple-mcp-server": {
            "command": "uv",
            "args": ["--directory", "/PATH/TO/REPOSITORY", "run", "server.py"]
        }
    }
}
```

## Adding New Tools

To add a new MCP tool:
1. Define a function decorated with `@mcp.tool()` in `server.py`
2. Include proper type hints and docstring for the tool description
3. Return string output from the tool function

Example pattern:
```python
@mcp.tool()
def tool_name(param: str) -> str:
    """Tool description for MCP"""
    # Implementation
    return result
```