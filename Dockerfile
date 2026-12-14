FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
COPY server.py docker_entry.py ./
COPY web ./web

EXPOSE 8775
CMD ["python", "docker_entry.py", "--port", "8775"]
