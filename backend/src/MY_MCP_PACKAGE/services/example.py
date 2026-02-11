"""Example service stub — replace with your actual service.

This shows the subprocess-wrapper pattern used by bird-mcp.
If your service uses an HTTP API instead, replace the subprocess
calls with httpx requests.
"""

from __future__ import annotations

import json
import logging
import os
import subprocess
from typing import Any

logger = logging.getLogger(__name__)


class ExampleService:
    """Wraps an external CLI tool as a subprocess.

    Replace this with your actual service implementation.
    """

    def __init__(self, api_key: str = "", timeout: int = 30) -> None:
        self.api_key = api_key
        self.timeout = timeout

    def _run(self, *args: str) -> Any:
        """Execute a CLI command and return parsed JSON output."""
        # TODO: Replace 'example-cli' with your actual CLI tool
        cmd = ["example-cli", *args, "--json"]
        env = {**os.environ}
        if self.api_key:
            env["API_KEY"] = self.api_key

        logger.info("Running: %s", " ".join(cmd))
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False,
            timeout=self.timeout,
            env=env,
        )

        if result.returncode != 0:
            stderr = result.stderr.strip() or f"command failed: {' '.join(args)}"
            raise RuntimeError(stderr)

        stdout = result.stdout.strip()
        if not stdout:
            return {}

        return json.loads(stdout)

    def search(self, query: str, limit: int = 10) -> dict[str, Any]:
        """Example search method."""
        return self._run("search", query, "--limit", str(limit))
