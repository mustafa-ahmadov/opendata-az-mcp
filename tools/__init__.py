from mcp.server.fastmcp import FastMCP

from tools.get_dataset_info import register_get_dataset_info_tool
from tools.get_resource_info import register_get_resource_info_tool
from tools.search_datasets import register_search_datasets_tool


def register_tools(mcp: FastMCP) -> None:
    """Register all MCP tools with the provided FastMCP instance."""
    register_search_datasets_tool(mcp)
    register_get_dataset_info_tool(mcp)
    register_get_resource_info_tool(mcp)
