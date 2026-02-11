# MY_MCP_PROJECT Backend

MY_MCP_DESCRIPTION

## Development

```bash
# Build the Docker image
docker compose build app

# Run locally
docker compose up -d app

# Check health
curl http://localhost:3000/healthz

# View logs
docker compose logs -f app
```

## Environment Variables

See `.env.example` for all available configuration options.
