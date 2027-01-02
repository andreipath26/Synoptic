FROM node:22-alpine@sha256:83d923b3c7447fd998cbada9d918d67f64efc7375a104f4ce681f0e8cd496400 AS frontend-build

WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend ./
RUN npm run build

FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    SYNOPTIC_DATABASE=/data/synoptic.db

WORKDIR /app
COPY pyproject.toml requirements.lock README.md ./
COPY app ./app
COPY scripts ./scripts
COPY packaging/container/entrypoint.sh ./packaging/container/entrypoint.sh
COPY --from=frontend-build /frontend/dist ./frontend/dist

RUN pip install --no-cache-dir -r requirements.lock \
    && pip install --no-cache-dir --no-deps . \
    && useradd --system --uid 10001 --create-home --home-dir /nonexistent --shell /usr/sbin/nologin synoptic \
    && mkdir -p /data \
    && chmod 0755 /app/packaging/container/entrypoint.sh \
    && chown -R synoptic:synoptic /app /data

VOLUME ["/data"]
EXPOSE 8000
USER synoptic

ENTRYPOINT ["/app/packaging/container/entrypoint.sh"]

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3).read()" || exit 1

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
