FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 v4l-utils \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY client.py .

ENV SERVER_URL=http://127.0.0.1:8000 \
    DEVICE_ID=camA \
    INGEST_TOKEN=supersecreto \
    VIDEO_DEV=/dev/video0 \
    WIDTH=640 \
    HEIGHT=480 \
    FPS=10 \
    JPEG_QUALITY=70

CMD ["python", "client.py"]
