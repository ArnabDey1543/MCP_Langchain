from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(locatoin:str)->str:
    """Get the weather location"""
    return "Its alwasys raining in california"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")