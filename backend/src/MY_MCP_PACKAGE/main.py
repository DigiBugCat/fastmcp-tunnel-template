from __future__ import annotations

import logging

from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import JSONResponse

from MY_MCP_PACKAGE.config import Settings, load_settings
from MY_MCP_PACKAGE.mcp_tools import ToolRegistry

# TODO: Import your service(s) here
# from MY_MCP_PACKAGE.services.example import ExampleService

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s - %(message)s")
logger = logging.getLogger(__name__)


class AppRuntime:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        # TODO: Initialize your services here
        # self.example = ExampleService(
        #     api_key=settings.example_api_key,
        #     timeout=settings.example_timeout,
        # )


def create_app(runtime: AppRuntime) -> FastMCP:
    mcp = FastMCP(name="MY_MCP_PROJECT")

    tools = ToolRegistry(runtime)
    tools.register(mcp)

    @mcp.custom_route(runtime.settings.health_path, methods=["GET"])
    async def health(_: Request) -> JSONResponse:
        return JSONResponse(
            {
                "ok": True,
                "mcp_path": runtime.settings.mcp_path,
            }
        )

    return mcp


def cli() -> None:
    settings = load_settings()
    runtime = AppRuntime(settings)

    app = create_app(runtime)
    logger.info(
        "Starting MY_MCP_PROJECT on %s:%s%s",
        settings.host,
        settings.port,
        settings.mcp_path,
    )
    app.run(
        transport="http",
        host=settings.host,
        port=settings.port,
        path=settings.mcp_path,
    )


if __name__ == "__main__":
    cli()
