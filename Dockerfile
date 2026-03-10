FROM astral/uv:python3.14-trixie-slim

# Install needed apt packages
RUN apt-get update -y && \
    apt-get install -y --no-install-recommends git && \
    rm -rf /var/lib/apt/lists/*

# Install dependencies
WORKDIR /app
ADD . /app/
RUN uv sync --frozen

# Run MCP server over stdio (no HTTP by default)
ENTRYPOINT ["uv", "run"]
CMD ["main.py"]
