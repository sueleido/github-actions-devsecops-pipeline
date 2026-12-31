FROM python:3.12-slim AS builder
WORKDIR /build
COPY app/main.py .
RUN python3 -m py_compile main.py

FROM python:3.12-slim
RUN useradd --create-home --shell /bin/false appuser
WORKDIR /app
COPY --from=builder /build/main.py .

USER appuser
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')" || exit 1
CMD ["python3", "main.py"]
