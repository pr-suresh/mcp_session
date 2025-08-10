"""
Simple test script for MCP weather tools (no OpenAI required)
"""

import asyncio
from mcp import StdioServerParameters, ClientSession, stdio_client

async def main():
    """Test the weather MCP tools directly"""
    
    print("🌍 MCP Weather Tools Test")
    print("=" * 50)
    
    # Connect to the MCP server
    server_params = StdioServerParameters(
        command="uv",
        args=["run", "server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            print("Connecting to MCP server...")
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            tool_names = [tool.name for tool in tools.tools]
            print(f"✅ Connected! Available tools: {tool_names}\n")
            
            # Test 1: Current Weather
            print("Test 1: Current Weather in Paris")
            print("-" * 30)
            result = await session.call_tool("get_current_weather", {"city": "Paris"})
            print(result.content[0].text if result.content else "No result")
            print()
            
            # Test 2: Weather Comparison
            print("Test 2: Compare London vs Tokyo")
            print("-" * 30)
            result = await session.call_tool("compare_weather", {
                "city1": "London",
                "city2": "Tokyo"
            })
            print(result.content[0].text if result.content else "No result")
            print()
            
            # Test 3: Weather Forecast
            print("Test 3: 3-day forecast for New York")
            print("-" * 30)
            result = await session.call_tool("get_weather_forecast", {
                "city": "New York",
                "days": 3
            })
            print(result.content[0].text if result.content else "No result")
            print()
            
            print("✨ All tests completed!")

if __name__ == "__main__":
    asyncio.run(main())