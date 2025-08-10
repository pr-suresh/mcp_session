"""Test script for the simple MCP tools"""

import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def test_simple_tools():
    """Test all the simple MCP tools"""
    
    server_params = StdioServerParameters(
        command="uv",
        args=["run", "server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            print("=" * 50)
            print("Testing Simple MCP Tools")
            print("=" * 50)
            
            # Test 1: Reverse Text
            print("\n1. Testing reverse_text:")
            result = await session.call_tool(
                "reverse_text",
                arguments={"text": "Hello World"}
            )
            print(f"   Input: 'Hello World'")
            print(f"   Output: {result.content[0].text}")
            
            # Test 2: Count Words
            print("\n2. Testing count_words:")
            test_text = """This is a test.
It has multiple lines.
And several words."""
            result = await session.call_tool(
                "count_words",
                arguments={"text": test_text}
            )
            print(f"   Input: Multi-line text")
            print(f"   Output:\n{result.content[0].text}")
            
            # Test 3: Calculate
            print("\n3. Testing calculate:")
            expressions = ["2 + 2", "10 * 5", "(8 + 2) * 3", "2 ** 8"]
            for expr in expressions:
                result = await session.call_tool(
                    "calculate",
                    arguments={"expression": expr}
                )
                print(f"   {expr} = {result.content[0].text}")
            
            # Test 4: Get Joke
            print("\n4. Testing get_joke:")
            result = await session.call_tool("get_joke", arguments={})
            print(f"   Joke: {result.content[0].text}")
            
            # Test 5: Transform Text
            print("\n5. Testing transform_text:")
            transformations = ["upper", "lower", "title", "capitalize", "swapcase"]
            test_string = "hello WORLD"
            for op in transformations:
                result = await session.call_tool(
                    "transform_text",
                    arguments={"text": test_string, "operation": op}
                )
                print(f"   {op:10} -> {result.content[0].text}")
            
            # Test 6: Generate Password
            print("\n6. Testing generate_password:")
            # Test with symbols
            result = await session.call_tool(
                "generate_password",
                arguments={"length": 16, "include_symbols": True}
            )
            print(f"   With symbols (16 chars): {result.content[0].text}")
            
            # Test without symbols
            result = await session.call_tool(
                "generate_password",
                arguments={"length": 12, "include_symbols": False}
            )
            print(f"   Without symbols (12 chars): {result.content[0].text}")
            
            print("\n" + "=" * 50)
            print("All tests completed successfully!")
            print("=" * 50)


if __name__ == "__main__":
    asyncio.run(test_simple_tools())