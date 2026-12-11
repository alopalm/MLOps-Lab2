# --- Stage 1: Builder ---
FROM python:3.13-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Instalar solo dependencias de producción exactas desde uv.lock en /app/.venv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

# --- Stage 2: Runtime ---
FROM python:3.13-slim AS runtime

WORKDIR /app

# Crear usuario no-root
RUN useradd --create-home --shell /bin/bash appuser

# Copiar entorno virtual desde builder y el código necesario
COPY --from=builder /app/.venv /app/.venv
COPY api ./api
COPY mylib ./mylib
COPY templates ./templates

ENV PATH="/app/.venv/bin:$PATH"
ENV PORT=8000

RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import os, urllib.request; urllib.request.urlopen(f'http://127.0.0.1:{os.environ.get(\"PORT\", 8000)}/health')" || exit 1

CMD ["sh", "-c", "uvicorn api.api:app --host 0.0.0.0 --port ${PORT:-8000}"]