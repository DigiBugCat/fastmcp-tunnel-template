FROM python:3.12-alpine

# TODO: Install your project-specific system dependencies here.
# Examples:
#   RUN apk add --no-cache ffmpeg curl ca-certificates    # for yt-dlp
#   RUN apk add --no-cache nodejs npm curl ca-certificates  # for Node.js CLIs
RUN apk add --no-cache curl ca-certificates

# TODO: Install your project-specific CLI tools here.
# Examples:
#   RUN npm install -g @steipete/bird                       # bird-cli
#   RUN curl -fsSL "$URL" -o /usr/local/bin/my-tool         # binary download

# Non-root user
RUN addgroup -g 1001 app && adduser -u 1001 -G app -s /bin/sh -D app

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src

RUN pip install --no-cache-dir --upgrade pip \
  && pip install --no-cache-dir .

RUN chown -R app:app /app

USER app

ENV PYTHONUNBUFFERED=1 \
    PORT=3000 \
    HOST=0.0.0.0 \
    MCP_PATH=/mcp \
    HEALTH_PATH=/healthz

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD curl -fsS "http://127.0.0.1:${PORT}${HEALTH_PATH}" >/dev/null || exit 1

CMD ["MY_MCP_PROJECT"]
