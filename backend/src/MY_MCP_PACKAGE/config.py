from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(slots=True)
class Settings:
    host: str
    port: int
    mcp_path: str
    health_path: str
    # TODO: Add your project-specific settings here
    # example_api_key: str
    # example_timeout: int


def _as_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    return int(raw)


def _normalized_path(path: str) -> str:
    if not path.startswith("/"):
        path = f"/{path}"
    return path


def load_settings() -> Settings:
    load_dotenv()

    # TODO: Load and validate your project-specific env vars here
    # example_api_key = os.getenv("EXAMPLE_API_KEY", "").strip()
    # if not example_api_key:
    #     raise RuntimeError("EXAMPLE_API_KEY is required")

    return Settings(
        host=os.getenv("HOST", "0.0.0.0"),
        port=_as_int("PORT", 3000),
        mcp_path=_normalized_path(os.getenv("MCP_PATH", "/mcp")),
        health_path=_normalized_path(os.getenv("HEALTH_PATH", "/healthz")),
        # TODO: Pass your settings here
        # example_api_key=example_api_key,
        # example_timeout=_as_int("EXAMPLE_TIMEOUT", 30),
    )
