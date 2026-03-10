"""Asynchronous HTTP client for the opendata.az CKAN API."""

from typing import Any

import httpx

from helpers.user_agent import USER_AGENT

BASE_URL = "https://opendata.az/api/3/action/"
TIMEOUT = 15.0


async def _post(action: str, data: dict[str, Any]) -> dict[str, Any]:
    """POST to a CKAN action and return the JSON response. Raises on HTTP errors or timeout."""
    url = f"{BASE_URL}{action}"
    async with httpx.AsyncClient(
        timeout=TIMEOUT,
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/json"},
    ) as client:
        resp = await client.post(url, json=data)
        resp.raise_for_status()
        body = resp.json()
    if not body.get("success"):
        raise ValueError(body.get("error", {}).get("message", "CKAN API returned success: false"))
    return body


async def package_search(query: str, rows: int = 10) -> dict[str, Any]:
    """
    Search for datasets (packages) on opendata.az.

    Args:
        query: Search keywords.
        rows: Maximum number of results (default 10).

    Returns:
        CKAN response with "result" containing "results" (list of datasets) and "count".
    """
    return await _post("package_search", {"q": query, "rows": rows})


async def package_show(dataset_id: str) -> dict[str, Any]:
    """
    Get full details of a dataset (package) by ID.

    Args:
        dataset_id: The package/dataset ID.

    Returns:
        CKAN response with "result" containing the dataset object (organization, resources, title, notes, tags, etc.).
    """
    return await _post("package_show", {"id": dataset_id})


async def resource_show(resource_id: str) -> dict[str, Any]:
    """
    Get full details of a resource (file) by ID.

    Args:
        resource_id: The resource ID.

    Returns:
        CKAN response with "result" containing the resource object (url, format, size, etc.).
    """
    return await _post("resource_show", {"id": resource_id})
