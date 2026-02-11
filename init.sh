#!/usr/bin/env bash
set -euo pipefail

# One-shot initializer for fastmcp-tunnel-template.
# Prompts for project name + subdomain, replaces placeholder tokens, then deletes itself.

echo "=== FastMCP Tunnel Template Initializer ==="
echo ""

# --- Prompt for project name ---
read -rp "Project name (e.g. bird-mcp): " PROJECT_NAME
if [[ -z "$PROJECT_NAME" ]]; then
  echo "Error: project name is required." >&2
  exit 1
fi

# --- Prompt for subdomain ---
read -rp "Subdomain (e.g. bird): " SUBDOMAIN
if [[ -z "$SUBDOMAIN" ]]; then
  echo "Error: subdomain is required." >&2
  exit 1
fi

# --- Prompt for description ---
read -rp "Short description (e.g. MCP server for X/Twitter via bird-cli): " DESCRIPTION
if [[ -z "$DESCRIPTION" ]]; then
  DESCRIPTION="MCP server wrapping ${PROJECT_NAME}"
fi

# --- Derive underscore variant ---
PACKAGE_NAME="${PROJECT_NAME//-/_}"

echo ""
echo "Project:     $PROJECT_NAME"
echo "Package:     $PACKAGE_NAME"
echo "Subdomain:   $SUBDOMAIN"
echo "Description: $DESCRIPTION"
echo ""
read -rp "Proceed? [Y/n] " CONFIRM
if [[ "${CONFIRM:-Y}" =~ ^[Nn] ]]; then
  echo "Aborted."
  exit 0
fi

# --- Find-and-replace placeholder tokens in all text files ---
# Exclude .git, node_modules, .tools, and binary files.
while IFS= read -r -d '' file; do
  if file --brief "$file" | grep -q text; then
    sed -i.bak \
      -e "s|MY_MCP_PROJECT|${PROJECT_NAME}|g" \
      -e "s|MY_MCP_PACKAGE|${PACKAGE_NAME}|g" \
      -e "s|MY_MCP_SUBDOMAIN|${SUBDOMAIN}|g" \
      -e "s|MY_MCP_DESCRIPTION|${DESCRIPTION}|g" \
      "$file"
    rm -f "${file}.bak"
  fi
done < <(find . -type f -not -path './.git/*' -not -path './node_modules/*' -not -path './.tools/*' -not -name 'init.sh' -print0)

# --- Rename the package source directory ---
if [[ -d "backend/src/MY_MCP_PACKAGE" ]]; then
  mv "backend/src/MY_MCP_PACKAGE" "backend/src/${PACKAGE_NAME}"
fi

# --- Self-delete ---
rm -f init.sh

# --- Stage everything ---
if command -v git >/dev/null 2>&1 && [[ -d .git ]]; then
  git add -A
  echo ""
  echo "All changes staged. Run: git commit -m 'Initialize ${PROJECT_NAME} from template'"
fi

echo ""
echo "Done! Template initialized as ${PROJECT_NAME}."
echo "Next steps:"
echo "  1. Fill in backend/src/${PACKAGE_NAME}/services/ with your business logic"
echo "  2. Define your tools in backend/src/${PACKAGE_NAME}/mcp_tools.py"
echo "  3. Mirror tools in mcp_server/server.py (proxy frontend)"
echo "  4. Update backend/Dockerfile with project-specific dependencies"
echo "  5. Copy backend/.env.example to .env and fill in secrets"
echo "  6. Run: make deploy"
