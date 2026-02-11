from __future__ import annotations

from typing import Any, TYPE_CHECKING

from fastmcp import FastMCP
from mcp.types import ToolAnnotations

if TYPE_CHECKING:
    from MY_MCP_PACKAGE.main import AppRuntime


class ToolRegistry:
    def __init__(self, runtime: AppRuntime) -> None:
        self.runtime = runtime

    def register(self, mcp: FastMCP) -> None:
        _ro = ToolAnnotations(readOnlyHint=True)

        # TODO: Replace with your actual tools.
        # Each tool is a function decorated with @mcp.tool().
        # Access services via self.runtime (e.g. self.runtime.example).
        #
        # Example:
        #
        # runtime = self.runtime
        #
        # @mcp.tool(annotations=_ro)
        # def search(query: str, limit: int = 10) -> dict[str, Any]:
        #     """Search for something.
        #
        #     Args:
        #         query: Search query string
        #         limit: Maximum number of results (default: 10)
        #
        #     Returns:
        #         Matching results.
        #     """
        #     try:
        #         return runtime.example.search(query, limit)
        #     except RuntimeError as exc:
        #         return {"error": "search_failed", "message": str(exc)}

        runtime = self.runtime  # noqa: F841 — used by tool closures

        @mcp.tool(annotations=_ro)
        def hello(name: str = "world") -> dict[str, Any]:
            """Say hello (example tool — replace me).

            Args:
                name: Who to greet (default: "world")

            Returns:
                Greeting message.
            """
            return {"message": f"Hello, {name}! This is MY_MCP_PROJECT."}
