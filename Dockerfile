FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /usr/local/bin/uv
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy PORT=8000

# Primero las dependencias: esta capa se reutiliza mientras no cambie uv.lock.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

COPY README.md ./
COPY src ./src
COPY datos ./datos
COPY conocimiento ./conocimiento
RUN uv sync --locked --no-dev

# Nunca como root.
RUN useradd --create-home app && mkdir .memoria && chown app .memoria
USER app
EXPOSE 8000
CMD ["uv", "run", "--no-sync", "soporte-api"]
