"""User-Agent sent to opendata.az for identification and support."""

from importlib.metadata import PackageNotFoundError, version

try:
    _version = version("opendata-az-mcp")
except PackageNotFoundError:
    _version = "0.0.0"
USER_AGENT = f"opendata-az-mcp/{_version}"
