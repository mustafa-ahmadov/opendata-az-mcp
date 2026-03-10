"""Get format, size, and direct download URL for a resource (file)."""

import httpx
from mcp.server.fastmcp import FastMCP

from helpers import ckan_client


def _format_size(size: int | None) -> str:
    if size is None:
        return "N/A"
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    if size < 1024 * 1024 * 1024:
        return f"{size / (1024 * 1024):.1f} MB"
    return f"{size / (1024 * 1024 * 1024):.1f} GB"


def register_get_resource_info_tool(mcp: FastMCP) -> None:
    @mcp.tool()
    async def get_resource_info(resource_id: str) -> str:
        """
        Get file format, size, and direct download URL for a specific data file on opendata.az.

        Use this when the user needs to download a file or get the link. Returns the
        resource format (e.g. CSV, XML, JSON), file size if available, and the URL
        to download the file. Do not load large files into context—instruct the user
        to download from the URL or use the URL in code to fetch locally.
        """
        try:
            response = await ckan_client.resource_show(resource_id)
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return f"Error: Resource with ID '{resource_id}' not found."
            return f"Error: HTTP {e.response.status_code} - {e!s}"
        except httpx.TimeoutException:
            return "Error: Request timed out. Try again later."
        except ValueError as e:
            return f"Error: {e!s}"
        except Exception as e:
            return f"Error: {e!s}"

        res = response.get("result", {})
        if not res:
            return f"Error: Resource with ID '{resource_id}' not found."

        name = res.get("name") or res.get("title") or "Unnamed"
        parts = [
            f"Resource: {name}",
            "",
            f"Resource ID: {resource_id}",
            f"Format: {res.get('format') or 'N/A'}",
            f"Size: {_format_size(res.get('size'))}",
            "",
            "Download URL:",
            res.get("url") or "(no URL)",
            "",
            "You can download this file from the URL above. Do not load very large files into context.",
        ]
        return "\n".join(parts)
