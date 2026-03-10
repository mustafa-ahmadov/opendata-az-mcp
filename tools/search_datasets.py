"""Search the opendata.az catalog by keyword."""

import httpx
from mcp.server.fastmcp import FastMCP

from helpers import ckan_client


def register_search_datasets_tool(mcp: FastMCP) -> None:
    @mcp.tool()
    async def search_datasets(query: str, limit: int = 10) -> str:
        """
        Search the Azerbaijan Open Data Portal (opendata.az) for datasets by keyword.

        Use this when the user asks for datasets on a topic (e.g. transport, health, economy).
        Returns a list of dataset titles, IDs, and short descriptions so you can suggest
        get_dataset_info(dataset_id) next for details and resource list.
        """
        try:
            response = await ckan_client.package_search(query=query, rows=limit)
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return f"No results or API unavailable for query: '{query}'."
            return f"Error: HTTP {e.response.status_code} - {e!s}"
        except httpx.TimeoutException:
            return "Error: Request timed out. The opendata.az API may be slow; try again."
        except Exception as e:
            return f"Error: {e!s}"

        result = response.get("result", {})
        datasets = result.get("results", [])
        total = result.get("count", len(datasets))

        if not datasets:
            return f"No datasets found for query: '{query}'"

        parts = [
            f"Found {total} dataset(s) for query: '{query}'",
            f"Showing up to {limit}:\n",
        ]
        for i, pkg in enumerate(datasets, 1):
            title = pkg.get("title") or "Untitled"
            pkg_id = pkg.get("id") or pkg.get("name") or ""
            notes = (pkg.get("notes") or "")[:200]
            org = pkg.get("organization")
            org_name = org.get("title", org.get("name", "")) if isinstance(org, dict) else str(org) if org else ""
            tags = pkg.get("tags", [])
            tag_names = [t.get("name", t) if isinstance(t, dict) else t for t in tags[:5]]
            parts.append(f"{i}. {title}")
            parts.append(f"   ID: {pkg_id}")
            if notes:
                parts.append(f"   Description: {notes}...")
            if org_name:
                parts.append(f"   Organization: {org_name}")
            if tag_names:
                parts.append(f"   Tags: {', '.join(str(t) for t in tag_names)}")
            parts.append("")

        return "\n".join(parts)
