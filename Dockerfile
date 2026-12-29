# Step 1: install the app and its locked dependencies.
FROM python:3.13-slim AS build
RUN pip install --no-cache-dir uv==0.13.9
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /app
# Dependencies change less often than code, so Docker can reuse this layer.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY README.md ./
COPY source ./src
RUN uv sync --locked --no-dev --no-editable

# Step 2: a clean image with only what is needed to run.
FROM python:3.13-slim
WORKDIR /app
COPY --from=build /app/.venv /app/.venv
# Do not run as root.
USER nobody
EXPOSE 8000
CMD ["/app/.venv/bin/uvicorn", "sample_shop.main:app", "--host", "0.0.0.0", "--port", "8000"]
