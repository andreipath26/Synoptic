FROM node:22-alpine AS frontend-build

WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend ./
RUN npm run build

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SYNOPTIC_DATABASE=/data/synoptic.db

WORKDIR /app
COPY pyproject.toml README.md ./
COPY app ./app
COPY --from=frontend-build /frontend/dist ./frontend/dist

RUN pip install --no-cache-dir ".[documents]" \
    && useradd --system --uid 10001 --create-home --home-dir /nonexistent --shell /usr/sbin/nologin synoptic \
    && mkdir -p /data \
    && chown -R synoptic:synoptic /app /data

VOLUME ["/data"]
EXPOSE 8000
USER synoptic

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3).read()" || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
