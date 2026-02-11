# MY_MCP_PROJECT Operational Notes

## Repo Layout
- `mcp_server/` — FastMCP frontend proxy (standalone, deployed to fastmcp.cloud)
- `backend/` — Python FastMCP server (Docker)
- `terraform/` — shared Cloudflare infra (tunnel + DNS + Access)

## Runtime Model
<!-- TODO: Describe your runtime model -->
<!-- Examples: -->
<!-- - All tools are synchronous — CLI commands return immediately. -->
<!-- - Async MCP contract: tool returns job_id, poll for completion. -->

## Authentication
- FastMCP OAuth with Google is enabled when `GOOGLE_CLIENT_ID` + `GOOGLE_CLIENT_SECRET` + `PUBLIC_BASE_URL` are set.
<!-- TODO: Document any project-specific auth requirements -->

## Tools
<!-- TODO: List your tools here -->
<!-- - `tool_name` — Description -->

## Deploy Pattern
- Cloudflare Tunnel exposes the backend at `MY_MCP_SUBDOMAIN.pantainos.net`.
- FastMCP frontend proxy on fastmcp.cloud handles OAuth + proxies to backend via CF Access.
