import logging
import os

from mcp.server.fastmcp import FastMCP

from tools import register_tools

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("opendata_az_mcp")

mcp = FastMCP("opendata.az MCP Server")
register_tools(mcp)

if __name__ == "__main__":
    mcp.run()
