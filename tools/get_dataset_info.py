"""Retrieve detailed metadata and list of resources for a dataset."""

import httpx
from mcp.server.fastmcp import FastMCP

from helpers import ckan_client


def register_get_dataset_info_tool(mcp: FastMCP) -> None:
    @mcp.tool()
    async def get_dataset_info(dataset_id: str) -> str:
        """
        Get detailed metadata for a specific dataset on opendata.az.

        Use this after search_datasets when the user wants details about a dataset.
        Returns organization name, full description, tags, and the list of attached
        resources (files). Use the resource IDs with get_resource_info(resource_id)
        to get the direct download URL for each file.
        """
        try:
            response = await ckan_client.package_show(dataset_id)
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return f"Error: Dataset with ID '{dataset_id}' not found."
            return f"Error: HTTP {e.response.status_code} - {e!s}"
        except httpx.TimeoutException:
            return "Error: Request timed out. Try again later."
        except ValueError as e:
            return f"Error: {e!s}"
        except Exception as e:
            return f"Error: {e!s}"

        pkg = response.get("result", {})
        if not pkg:
            return f"Error: Dataset with ID '{dataset_id}' not found."

        title = pkg.get("title") or "Unknown"
        parts = [f"Dataset: {title}", "", f"ID: {dataset_id}"]

        org = pkg.get("organization")
        if org:
            org_name = org.get("title", org.get("name", "Unknown")) if isinstance(org, dict) else str(org)
            parts.append("")
            parts.append(f"Organization: {org_name}")

        notes = pkg.get("notes")
        if notes:
            parts.append("")
            parts.append("Description:")
            parts.append(notes[:1500] + ("..." if len(notes) > 1500 else ""))

        tags = pkg.get("tags", [])
        if tags:
            tag_names = [t.get("name", t) if isinstance(t, dict) else t for t in tags[:15]]
            parts.append("")
            parts.append(f"Tags: {', '.join(str(t) for t in tag_names)}")

        resources = pkg.get("resources", [])
        parts.append("")
        parts.append(f"Resources ({len(resources)} file(s)):")
        for r in resources:
            rid = r.get("id") or r.get("name") or ""
            rname = r.get("name") or r.get("title") or "Unnamed"
            fmt = r.get("format", "")
            parts.append(f"  - {rname} (ID: {rid}, format: {fmt or 'N/A'})")

        return "\n".join(parts)
