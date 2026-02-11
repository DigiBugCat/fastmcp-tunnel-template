"""FastMCP proxy frontend for MY_MCP_PROJECT.

This thin frontend handles OAuth authentication via fastmcp.cloud and
proxies all tool calls to the backend service protected by Cloudflare Access.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator

from fastmcp import Client, FastMCP
from fastmcp.client.transports import StreamableHttpTransport
from mcp.types import ToolAnnotations

BACKEND_URL = os.environ.get("BACKEND_URL", "https://MY_MCP_SUBDOMAIN.pantainos.net/mcp")
CF_CLIENT_ID = os.environ.get("CF_ACCESS_CLIENT_ID", "")
CF_CLIENT_SECRET = os.environ.get("CF_ACCESS_CLIENT_SECRET", "")


def _make_backend_client() -> Client:
    """Create a backend MCP client with Cloudflare Access headers."""
    headers = {}
    if CF_CLIENT_ID and CF_CLIENT_SECRET:
        headers["CF-Access-Client-Id"] = CF_CLIENT_ID
        headers["CF-Access-Client-Secret"] = CF_CLIENT_SECRET

    transport = StreamableHttpTransport(BACKEND_URL, headers=headers)
    return Client(transport)


@asynccontextmanager
async def _backend_session() -> AsyncIterator[Client]:
    """Context manager for backend client sessions."""
    client = _make_backend_client()
    async with client:
        yield client


mcp = FastMCP("MY_MCP_PROJECT")
_ro = ToolAnnotations(readOnlyHint=True)


# TODO: Add your proxy tool definitions here.
# Each tool should mirror a backend tool and proxy the call.
#
# Example:
#
# @mcp.tool(annotations=_ro)
# async def example_tool(query: str, limit: int = 10) -> dict[str, Any]:
#     """Search for something.
#
#     Args:
#         query: Search query string
#         limit: Maximum number of results (default: 10)
#
#     Returns:
#         Matching results.
#     """
#     async with _backend_session() as backend:
#         result = await backend.call_tool("example_tool", {"query": query, "limit": limit})
#         return _extract_result(result)


def _extract_result(result: Any) -> dict[str, Any]:
    """Extract the actual result from MCP tool response."""
    if isinstance(result, dict):
        return result
    if hasattr(result, "content") and result.content:
        first = result.content[0]
        if hasattr(first, "text"):
            import json

            try:
                return json.loads(first.text)
            except json.JSONDecodeError:
                return {"raw": first.text}
    return {"raw": str(result)}


def cli() -> None:
    """Run the MCP server."""
    import logging

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s - %(message)s"
    )

    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8000"))
    path = os.environ.get("MCP_PATH", "/mcp")

    logging.info("Starting MY_MCP_PROJECT frontend on %s:%s%s", host, port, path)
    logging.info("Backend URL: %s", BACKEND_URL)

    mcp.run(transport="http", host=host, port=port, path=path)


if __name__ == "__main__":
    cli()
