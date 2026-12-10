# CampNect — Dockerfile for Koyeb (free tier, no card)
# Build: docker build -t campnect .
# Run:  docker run -e PORT=8000 -e SECRET_KEY=... -e ALLOWED_HOSTS=... -p 8000:8000 campnect
# Koyeb uses this automatically when deploying from the GitHub repo.
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY CampNect_Backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# start.sh runs migrations + collectstatic, then serves with Daphne
# (HTTP + WebSockets) on $PORT, which Koyeb sets automatically.
CMD ["bash", "start.sh"]
