# Weather MCP Tool Testing Guide

## Setup Instructions

### 1. Get API Keys

#### OpenWeatherMap API (Required)
1. Go to https://openweathermap.org/api
2. Sign up for a free account
3. Get your API key from the dashboard
4. Add to `.env` file:
```bash
OPENWEATHER_API_KEY=your_api_key_here
```

#### OpenAI API (Optional - for LangGraph agent)
1. Go to https://platform.openai.com
2. Create an account and get API key
3. Add to `.env` file:
```bash
OPENAI_API_KEY=your_openai_key_here
```

### 2. Install Dependencies
```bash
uv sync
```

### 3. Update Cursor MCP Settings
Open Command Palette (CMD/CTRL+SHIFT+P) → "View: Open MCP Settings" and add:
```json
{
    "mcpServers": {
        "mcp-server": {
            "command": "uv",
            "args": ["--directory", "/path/to/AIE7-MCP-Session", "run", "server.py"]
        }
    }
}
```

## Testing Options

### Option 1: Test in Cursor (Easiest)
After updating MCP settings and restarting Cursor:
1. Open a new chat
2. Ask questions like:
   - "What's the weather in Paris?"
   - "Compare weather between NYC and London"
   - "Give me a 3-day forecast for Tokyo"

### Option 2: Simple Direct Test (No OpenAI needed)
```bash
uv run test_weather_simple.py
```

This will:
- Connect to your MCP server
- Test all three weather tools
- Show formatted JSON results

### Option 3: Full LangGraph Agent Test
```bash
uv run test_langgraph_weather.py
```

This will:
- Create an AI agent that can use your weather tools
- Test complex queries that require reasoning
- Show how the agent decides which tools to use

## What You've Built

### Three Weather Tools:

1. **get_current_weather(city)**
   - Returns current temperature, conditions, humidity, wind speed
   - Example: `get_current_weather("London")`

2. **get_weather_forecast(city, days)**
   - Returns daily forecast up to 5 days
   - Example: `get_weather_forecast("Paris", 3)`

3. **compare_weather(city1, city2)**
   - Compares current conditions between two cities
   - Example: `compare_weather("Miami", "Seattle")`

## How It Works with LangGraph

1. **MCP Server** (server.py) exposes your tools via stdio protocol
2. **LangGraph Agent** connects to the server and discovers available tools
3. **Agent decides** which tool to use based on the user's question
4. **Tool executes** and returns data to the agent
5. **Agent formats** the response for the user

## Example LangGraph Flow

User: "Should I visit Paris or Rome this weekend?"

Agent thinking:
1. Need weather forecast for both cities
2. Call `get_weather_forecast("Paris", 3)`
3. Call `get_weather_forecast("Rome", 3)`
4. Compare results and make recommendation

## Troubleshooting

### "API key not configured"
- Make sure `.env` file exists with your keys
- Check that `.env` is in the same directory as server.py

### "Could not fetch weather"
- Check your internet connection
- Verify API key is valid
- Try with a major city name (e.g., "London" not "Lndn")

### "Connection refused" in tests
- Make sure no other instance of server.py is running
- Check that uv is installed: `uv --version`

## Next Steps

1. **Add more tools**: Weather alerts, historical data, air quality
2. **Enhance agent**: Add memory, multi-step planning
3. **Build UI**: Create a web interface for your weather agent
4. **Deploy**: Host your MCP server for remote access