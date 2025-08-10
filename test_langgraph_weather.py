"""
Test script for using MCP weather tools with LangGraph agent
"""

import asyncio
import os
from dotenv import load_dotenv
from langchain_mcp_adapters import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

load_dotenv()

async def test_weather_agent():
    """Test the weather MCP tools with a LangGraph agent"""
    
    # Initialize the MCP client and connect to your server
    async with MultiServerMCPClient() as client:
        # Connect to your MCP server running locally
        await client.connect_stdio("uv", "run", "server.py")
        
        # Get all available tools from the MCP server
        tools = await client.get_tools()
        print(f"Available tools: {[tool.name for tool in tools]}\n")
        
        # Create a LangGraph agent with the MCP tools
        model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        agent = create_react_agent(model, tools)
        
        # Test queries for the agent
        test_queries = [
            "What's the current weather in New York?",
            "Compare the weather between London and Paris",
            "Give me a 3-day forecast for Tokyo",
            "Should I plan an outdoor event in San Francisco this weekend? Check the forecast.",
            "Which city has better weather right now: Miami or Seattle?"
        ]
        
        print("=" * 60)
        print("Testing Weather Agent with LangGraph")
        print("=" * 60)
        
        for query in test_queries:
            print(f"\n📍 Query: {query}")
            print("-" * 40)
            
            # Stream the agent's response
            async for chunk in agent.astream({"messages": [("user", query)]}):
                # Print agent's actions and final answer
                if "agent" in chunk:
                    for message in chunk["agent"]["messages"]:
                        if hasattr(message, "content") and message.content:
                            print(f"🤖 Agent: {message.content}")
                        elif hasattr(message, "tool_calls") and message.tool_calls:
                            for tool_call in message.tool_calls:
                                print(f"🔧 Using tool: {tool_call['name']}")
                                print(f"   Args: {tool_call['args']}")
                
                # Print tool results
                if "tools" in chunk:
                    for message in chunk["tools"]["messages"]:
                        if hasattr(message, "content"):
                            # Parse and format the tool output for readability
                            content = message.content
                            if content.startswith("{"):
                                print(f"📊 Result: {content[:200]}..." if len(content) > 200 else f"📊 Result: {content}")
                            else:
                                print(f"📊 Result: {content}")
            
            print()

async def test_direct_tools():
    """Test calling MCP tools directly without an agent"""
    
    print("\n" + "=" * 60)
    print("Testing Direct MCP Tool Calls")
    print("=" * 60)
    
    async with MultiServerMCPClient() as client:
        await client.connect_stdio("uv", "run", "server.py")
        tools = await client.get_tools()
        
        # Find our weather tools
        weather_tools = {tool.name: tool for tool in tools if "weather" in tool.name}
        
        if "get_current_weather" in weather_tools:
            print("\n🌤️  Testing get_current_weather for London:")
            result = await weather_tools["get_current_weather"].ainvoke({"city": "London"})
            print(result)
        
        if "compare_weather" in weather_tools:
            print("\n🌡️  Testing compare_weather between NYC and LA:")
            result = await weather_tools["compare_weather"].ainvoke({
                "city1": "New York",
                "city2": "Los Angeles"
            })
            print(result)
        
        if "get_weather_forecast" in weather_tools:
            print("\n📅 Testing get_weather_forecast for Paris (3 days):")
            result = await weather_tools["get_weather_forecast"].ainvoke({
                "city": "Paris",
                "days": 3
            })
            print(result)

if __name__ == "__main__":
    # Check for required environment variables
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not set in .env file")
        print("   The LangGraph agent test will not work without it.")
        print("   You can still test direct tool calls.\n")
    
    if not os.getenv("OPENWEATHER_API_KEY"):
        print("❌ Error: OPENWEATHER_API_KEY not set in .env file")
        print("   Please get a free API key from: https://openweathermap.org/api")
        print("   Then add it to your .env file")
        exit(1)
    
    # Run the tests
    asyncio.run(test_weather_agent())
    asyncio.run(test_direct_tools())